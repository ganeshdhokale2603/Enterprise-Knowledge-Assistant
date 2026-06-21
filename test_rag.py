from rag.retriever import retrieve_context

questions = [
    "What is the leave policy?",
    "What is the escalation process for P1 incidents?",
    "What are the Angular coding standards?",
    "How do I reset my password?"
]

for q in questions:
    print("\n" + "="*80)
    print("QUESTION:", q)
    print("="*80)

    docs = retrieve_context(q)

    for idx, doc in enumerate(docs, start=1):
        print(f"\nContext {idx}")
        print(doc)