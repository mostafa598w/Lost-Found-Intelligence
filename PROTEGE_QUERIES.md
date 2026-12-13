# Protégé Queries and Expected Results

This guide uses the individuals and axioms already present in `ontology/LostAndFound.owl`. Pellet was run locally with Owlready2 0.48 and Java 11; the results below are from that run.

## Run the DL Query tab

1. Open `ontology/LostAndFound.owl` in Protégé.
2. In the **Reasoner** menu, choose **Pellet**. If Pellet is not installed, install it from Protégé's plugin manager, restart Protégé, and reopen the ontology.
3. Choose **Start reasoner** and wait for classification to finish.
4. Open **Window → Tabs → DL Query**.
5. Enter one Manchester class expression from the table and click **Execute**.

## Queries and results

| Query in the DL Query tab | Expected result | Why it appears |
|---|---|---|
| `MobilePhone` | `Phone1` | Pellet applies the equivalent-class axiom: an `Item` whose `hasCategory` value is `MobilePhoneCategory` is a `MobilePhone`. |
| `ElectronicItem` | `Phone1` | `MobilePhone` is a subclass of `ElectronicItem`, so the type is inherited. |
| `Item` | `Phone1` | `Phone1` is asserted as an `Item`; it is also the superclass of `ElectronicItem`. |
| `Item and hasCategory value MobilePhoneCategory` | `Phone1` | This asks for items satisfying the category restriction directly. |
| `ItemCategory` | `BagCategory`, `CameraCategory`, `ClothingCategory`, `DocumentCategory`, `KeysCategory`, `LaptopCategory`, `MobilePhoneCategory`, `TabletCategory`, `WalletCategory`, `WatchCategory` | These are the ten named category individuals in the ontology. |
| `FoundReport` | No results | The base ontology contains no example found-report individual. Reports entered in the app are created at runtime and are not automatically written back to this OWL file. |

The same class membership results were returned by the local Pellet verification:

```text
MobilePhone:    Phone1
ElectronicItem: Phone1
Item:           Phone1
ItemCategory:   the ten category individuals listed above
FoundReport:    (empty)
```

## Optional SPARQL query

Protégé's DL Query tab is the recommended way to inspect **inferred** class membership. If the SPARQL Query tab/plugin is installed, this query asks for the asserted category fact in the OWL file:

```sparql
PREFIX : <https://example.org/lost-and-found#>

SELECT ?item
WHERE {
  ?item :hasCategory :MobilePhoneCategory .
}
```

Expected row:

```text
item
https://example.org/lost-and-found#Phone1
```

This SPARQL query reads the asserted `hasCategory` triple. Do not assume a SPARQL plugin will include Pellet's inferred triples; use the DL Query result above to demonstrate the inference.

## Demonstrate a changed inference

1. In Protégé's **Individuals** view, select `Phone1`.
2. In **Object property assertions**, remove `hasCategory MobilePhoneCategory` and add `hasCategory WalletCategory`.
3. Run **Reasoner → Synchronize reasoner** (or stop and start the reasoner).
4. Run `Wallet` and `PersonalBelonging` in the DL Query tab. Both should return `Phone1`.
5. Run `MobilePhone` and `ElectronicItem`. They should return no results for `Phone1` after its old category assertion is removed.

The Wallet result follows the ontology axioms `Wallet ≡ Item and hasCategory value WalletCategory` and `Wallet ⊑ PersonalBelonging ⊑ Item`. These are Pellet inferences from OWL axioms and facts, not Python similarity rules.

To preserve the repository's original sample, choose **File → Revert** or close without saving after the demonstration.
