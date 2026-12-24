from model import NPL

npl = NPL()

results = npl.predict(
    "I love astronomy, black holes, planets and space exploration",
    top_k=5
)

for result in results:
    print(result)
    print("-" * 50)