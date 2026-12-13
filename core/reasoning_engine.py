"""OWL individuals and Pellet reasoning. الاستدلال هنا صادر فعلياً من Pellet."""
from pathlib import Path
from tempfile import TemporaryDirectory
from datetime import date
from owlready2 import sync_reasoner_pellet
from .ontology_manager import load_ontology

def _safe_name(value):
    """Create a stable OWL identifier from a database id."""
    return "report_" + str(value).replace("-", "_").replace(" ", "_")

def add_lost_item(onto, report):
    """Add a lost report and its item facts to the ontology."""
    return _add_report(onto, report, "LostReport", "lostAt")

def add_found_item(onto, report):
    """Add a found report and its item facts to the ontology."""
    return _add_report(onto, report, "FoundReport", "foundAt")

def _add_report(onto, report, report_type, place_property):
    """Create report/item/location individuals from persisted facts."""
    with onto:
        report_cls = getattr(onto, report_type)
        report_ind = report_cls(_safe_name(report["id"]))
        item = onto.Item("item_" + str(report["id"]).replace("-", "_"))
        report_ind.describesItem = [item]
        item.itemName = [report.get("item_name", "")]
        item.itemDescription = [report.get("description", "")]
        if report.get("color"):
            item.itemColor = [report["color"]]
            item.hasColor = [onto.Color(report["color"].replace(" ", "_").title())]
        if report.get("brand"):
            item.itemBrand = [report["brand"]]
        if report.get("serial_number"):
            item.serialNumber = [report["serial_number"]]
            item.itemIdentifier = [report["serial_number"]]
        category = report.get("category", "Other")
        known = {"Mobile Phone":"MobilePhoneCategory","Laptop":"LaptopCategory","Wallet":"WalletCategory","Bag":"BagCategory","Keys":"KeysCategory","Watch":"WatchCategory","Tablet":"TabletCategory","Camera":"CameraCategory","Document":"DocumentCategory","Clothing":"ClothingCategory"}
        if category in known:
            cat = getattr(onto, known[category])
        else:
            # Prefix individual names so category values like Tablet never pun with OWL classes.
            cat = onto.ItemCategory("category_" + category.replace(" ", "_").lower())
            cat.categoryName = [category]
        item.hasCategory = [cat]
        loc_text = report.get("location", "")
        if loc_text:
            loc = onto.Location("location_" + str(abs(hash(loc_text))))
            loc.locationName = [loc_text]
            getattr(report_ind, place_property).append(loc)
        if report.get("report_date"):
            report_ind.reportDate = [date.fromisoformat(str(report["report_date"])[:10])]
        if report.get("contact"):
            person = onto.Person("person_" + str(abs(hash(report["contact"].strip().lower()))))
            report_ind.reportedBy = [person]
            person.hasReport.append(report_ind)
        return report_ind

def run_reasoner(onto=None):
    """Run the Pellet DL reasoner; Java/Pellet failures are surfaced to caller."""
    onto = onto or load_ontology()
    sync_reasoner_pellet(onto, infer_property_values=True, infer_data_property_values=True, debug=0)
    return onto

def get_inferred_classes(individual):
    """Return named classes present after reasoning."""
    # INDIRECT_is_a exposes reasoner memberships plus named superclass closure.
    return sorted({c.name for c in individual.INDIRECT_is_a if hasattr(c, "name")})

def find_possible_matches(lost_report, found_reports):
    """Return candidates from OWL inferred category compatibility, not similarity scores."""
    onto = load_ontology()
    lost = add_lost_item(onto, lost_report)
    found = [add_found_item(onto, report) for report in found_reports]
    run_reasoner(onto)
    lost_item = lost.describesItem[0]
    lost_types = set(get_inferred_classes(lost_item))
    results = []
    for report, found_ind in zip(found_reports, found):
        item = found_ind.describesItem[0]
        found_types = set(get_inferred_classes(item))
        common = sorted((lost_types & found_types) - {"Item", "Thing"})
        if common:
            definition = _definition_for(common[0])
            results.append({"found_report": report, "owl_classes": common,
                            "explanation": "Pellet classified both item individuals as " + ", ".join(common) + ". Logical basis: " + definition})
    return results

def explain_inference(individual):
    """Explain asserted and inferred named types with ontology definition hints."""
    types = get_inferred_classes(individual)
    return {"individual": individual.name, "classes": types,
            "explanation": "Pellet materialized these named types from ontology axioms and asserted facts: " + "; ".join(_definition_for(t) for t in types)}

def _definition_for(class_name):
    """Describe the actual necessary/sufficient class axiom or superclass axiom."""
    category = {"MobilePhone":"MobilePhoneCategory","Laptop":"LaptopCategory","Wallet":"WalletCategory","Bag":"BagCategory","Keys":"KeysCategory","Watch":"WatchCategory","Tablet":"TabletCategory","Camera":"CameraCategory","Document":"DocumentCategory","Clothing":"ClothingCategory"}
    if class_name in category:
        return f"{class_name} ≡ Item and hasCategory value {category[class_name]}"
    parents = {"ElectronicItem":"Item","PersonalBelonging":"Item","Accessory":"Item","MobilePhone":"ElectronicItem","Laptop":"ElectronicItem","Tablet":"ElectronicItem","Camera":"ElectronicItem","Wallet":"PersonalBelonging","Bag":"PersonalBelonging","Keys":"PersonalBelonging","Watch":"Accessory","Document":"Item","Clothing":"Item"}
    if class_name in parents:
        return f"{class_name} is a subclass of {parents[class_name]}"
    return f"{class_name} is an asserted ontology type or superclass membership"
