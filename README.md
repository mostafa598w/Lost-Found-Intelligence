# Lost & Found Intelligence

An academic OWL 2 and Streamlit system for documenting lost and found belongings, inferring item types with Pellet, and ranking possible candidates with transparent Python criteria.

## Project overview and objectives

The system addresses the difficulty of finding belongings across separate reports. It records lost and found reports, uses an OWL ontology to represent domain concepts and infer item classifications, and independently ranks found reports by category, color, brand, location, description, and date. A ranking is a lead for human review; it never verifies ownership.

## Architecture and technologies

- Python 3.11+, Streamlit, Pandas, Plotly
- OWL 2 ontology in `ontology/LostAndFound.owl`, editable with Protégé
- Owlready2 integration and Pellet DL reasoning (requires Java 11+)
- SQLite local database (`data/lost_found.db`)
- Modular modules under `core/`, `database/`, with seven Streamlit pages under `pages/`

The Streamlit UI calls SQLite CRUD functions, then separately calls `reasoning_engine` for Pellet classification and `matching_engine` for weighted ranking. The score is not an OWL entailment.

## Ontology design

Hierarchy: `Item` has `ElectronicItem` (MobilePhone, Laptop, Tablet, Camera), `PersonalBelonging` (Wallet, Keys, Bag), `Accessory` (Watch), plus Document and Clothing. Reports, people, locations, categories, conditions, matching candidates and verified matches are modeled as separate classes.

Object properties include `describesItem`, `reportedBy`, `hasLocation`, `hasCategory`, `hasColor`, `hasCondition`, `foundAt`, `lostAt`, `hasReport`, `hasPossibleMatch`, and `hasMatchingCharacteristic`. Data properties include `itemName`, `itemDescription`, `itemColor`, `itemBrand`, `reportDate` (xsd:date), `itemIdentifier`, `locationName`, `serialNumber`, `isVerified`, and `categoryName`.

Logical definitions are necessary and sufficient restrictions: for example, `MobilePhone ≡ Item and hasCategory value MobilePhoneCategory`. Equivalent definitions cover the selectable categories (Mobile Phone, Laptop, Tablet, Camera, Wallet, Bag, Keys, Watch, Document, and Clothing). Assert a category individual and Pellet infers the specific class and its parent classes. Other category values remain generic items. There are no OWL axioms that infer identity or ownership.

## Matching algorithm

Default weights: category 25%, color 20%, brand 15%, location 20%, description 10%, date 10%. Exact matches contribute 1; text fields use normalized string similarity; unavailable date comparison gets a conservative partial credit. Factors are normalized against configured weights. The UI displays score, agreement, differences, and missing information. OWL classifications are displayed separately.

## Database

SQLite tables: `users`, `lost_reports`, `found_reports`, `matches`, `claims`, `activity_logs`. Required fields are validated before inserts/updates, SQL values are parameterized, foreign keys are enabled, and records persist in the DB file between local app restarts. The default app has no individual account sign-in; reports are shared on that installation. Claims can be reviewed only when an administrator password is configured in Streamlit secrets.

## Installation and run

Install Python 3.11+ and Java 11 or newer. Then in PowerShell:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If Java is installed but not on PATH, set `JAVA_HOME` and add its `bin` directory to PATH before launching. The first dashboard page has a button to seed ten lost and ten found examples.

## Protégé and reasoning

Open `ontology/LostAndFound.owl` in Protégé. In the Reasoner menu choose Pellet if installed as a Protégé plugin, or HermiT (built in), then choose Start reasoner. The reasoner should classify Phone1 as MobilePhone and ElectronicItem from the `hasCategory` value. To see changed inference, change its category assertion to WalletCategory, reclassify, and compare. Do not save experimental changes over the repository file unless intended.

The application invokes Pellet using Owlready2 `sync_reasoner_pellet`; it does not substitute Python rules for OWL inference. The Knowledge Base page shows ontology vocabulary. Smart Matching displays Pellet output alongside the independent score.

For copy-ready Protégé DL Query expressions, expected results, an optional SPARQL query, and a category-change demonstration, see [`PROTEGE_QUERIES.md`](PROTEGE_QUERIES.md).

## Tests and example scenarios

```powershell
python -m unittest discover -s tests -v
```

`test_reasoning.py` runs Pellet and checks inferred MobilePhone, ElectronicItem and Item memberships, then changes the asserted category and checks the changed result. It requires Java. Database tests cover CRUD, required field rejection, and administrator-only decisions. Matching tests cover strong candidate, weak/no-match, and rank ordering. The dashboard demo supplies ten records of each type, diverse categories, colors, locations, and known high-similarity pairs.

## Streamlit Community Cloud

Push the repository to GitHub and create a Streamlit Community Cloud app pointing to `app.py`. Community Cloud currently uses Debian 11 and defaults to Python 3.12; keep Python 3.12 selected in the app's Advanced settings. `requirements.txt` resolves to releases compatible with Python 3.12. `packages.txt` installs Debian's `default-jre-headless` metapackage, which selects the distribution's supported OpenJDK headless runtime (Java 11 on Bullseye, Java 17 on Bookworm). Both Java 11 and Java 17 were tested with Owlready2's bundled Pellet reasoner against the repository ontology, including the category-change inference test. In app settings, add `ADMIN_PASSWORD` to Secrets to enable claim review. SQLite is local ephemeral storage on Community Cloud: records may be lost on restart, rebuild, or instance replacement. For production persistence, replace SQLite with a managed PostgreSQL service and protect credentials with Streamlit secrets.

## GitHub upload

```powershell
git init
git add .
git commit -m "Build Lost and Found Intelligence"
git branch -M main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```

Do not commit secrets or the local SQLite database.
