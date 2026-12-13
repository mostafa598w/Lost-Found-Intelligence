# Representative test cases

Executed locally with Python 3.13, Owlready2 0.48, Java 17.0.21.1 (Temurin), and Pellet.

| Case | Input facts / applicable axioms | Expected inference/result | Actual result | Status |
|---|---|---|---|---|
| Classification | Item hasCategory MobilePhoneCategory; `MobilePhone ≡ Item and hasCategory value MobilePhoneCategory`; `MobilePhone ⊑ ElectronicItem ⊑ Item` | MobilePhone, ElectronicItem, Item | Pellet returned all three memberships through inferred type and superclass closure | PASS |
| Changed fact | Same individual rebuilt with hasCategory WalletCategory; wallet definition plus Wallet ⊑ PersonalBelonging ⊑ Item | Wallet, PersonalBelonging, Item; no MobilePhone | Pellet returned Wallet ancestry and no MobilePhone type | PASS |
| High similarity | Same category, color, brand, location, description, and date | Score ≥ 90 | Score 100 | PASS |
| Low/no match | Different category/color/brand/location/description and year | Score < 50; empty input candidate list yields no result | Low comparison < 50; empty input returned [] | PASS |
| Invalid/empty report | Missing required report fields | ValueError, no insert | Required-field check rejected it | PASS |
| Duplicate report | Same item, category, location, date in same report type | Reject duplicate | Unique index translated to clear ValueError | PASS |
| Ownership claim | Claim submitted with claimant and proof | New claim stays Pending; non-admin cannot approve | Pending state retained; non-admin decision raised PermissionError | PASS |
| DB CRUD | Create, read, edit, delete one report | Values persist and row can be removed | All operations succeeded | PASS |

Run with `python -m unittest discover -s tests -v`. Integration tests invoke the actual Pellet process and require Java 11+.
