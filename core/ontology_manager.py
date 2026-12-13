"""Ontology loading and metadata helpers. التعليقات بالعربي لتسهيل المناقشة."""
from pathlib import Path
from owlready2 import get_ontology, World

ONTOLOGY_PATH = Path(__file__).resolve().parents[1] / "ontology" / "LostAndFound.owl"

def load_ontology(world=None):
    """Load ontology from repository; تحميل ملف المعرفة المحلي."""
    world = world or World()
    return world.get_ontology(str(ONTOLOGY_PATH)).load()

def ontology_summary(onto):
    """Return named classes and properties for the knowledge-base page."""
    return {
        "classes": sorted(c.name for c in onto.classes()),
        "object_properties": sorted(p.name for p in onto.object_properties()),
        "data_properties": sorted(p.name for p in onto.data_properties()),
        "individuals": sorted(i.name for i in onto.individuals()),
    }
