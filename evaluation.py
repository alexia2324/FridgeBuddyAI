from rouge_score import rouge_scorer
import evaluate

test_cases = [
    {
        "reference": "Use eggs and cheese to make an omelette.",
        "generated": "Use eggs and cheese to prepare an omelette."
    },
    {
        "reference": "Mix tomatoes and eggs then bake.",
        "generated": "Bake eggs together with tomatoes."
    },
    {
        "reference": "Prepare a Greek egg dish with feta.",
        "generated": "You can make a Greek-style egg bake using feta cheese."
    }
]

# ROUGE
print("=== REZULTATE ROUGE ===")

scorer = rouge_scorer.RougeScorer(
    ["rouge1", "rougeL"],
    use_stemmer=True
)

rouge1_total = 0
rougeL_total = 0

for i, case in enumerate(test_cases, start=1):
    scores = scorer.score(
        case["reference"],
        case["generated"]
    )

    rouge1 = scores["rouge1"].fmeasure
    rougeL = scores["rougeL"].fmeasure

    rouge1_total += rouge1
    rougeL_total += rougeL

    print(f"\nTest {i}")
    print(f"ROUGE-1: {rouge1:.4f}")
    print(f"ROUGE-L: {rougeL:.4f}")

avg_rouge1 = rouge1_total / len(test_cases)
avg_rougeL = rougeL_total / len(test_cases)

print("\n=== MEDIA ROUGE ===")
print(f"ROUGE-1: {avg_rouge1:.4f}")
print(f"ROUGE-L: {avg_rougeL:.4f}")

print("\n" + "=" * 30 + "\n")

# BLEU
print("=== REZULTATE BLEU ===")

bleu = evaluate.load("bleu")

predictions = [case["generated"] for case in test_cases]
references = [[case["reference"]] for case in test_cases]

results = bleu.compute(
    predictions=predictions,
    references=references
)

print(results)