from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

text = Path("data/machine_learning.txt").read_text(encoding="utf-8")

for size in [300, 1000, 2000]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=0
    )

    chunks = splitter.split_text(text)

    print(f"\nChunk size: {size}")
    print(f"Number of chunks: {len(chunks)}")

    for i, chunk in enumerate(chunks[:3], start=1):
        print(f"\nChunk {i}:")
        print(chunk)