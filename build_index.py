import os
import faiss
import pandas as pd
from pathlib import Path
from utils.oai import OAIEmbedding
from utils.index import FAISSIndex
from utils.logging import log
from utils.lock import acquire_lock
from constants import INDEX_DIR

def create_faiss_index(csv_path: str, text_column: str) -> str:
    chunk_size = 512
    chunk_overlap = 51
    log(f"Chunk size: {chunk_size}, chunk overlap: {chunk_overlap}")

    file_name = Path(csv_path).stem
    index_persistent_path = Path(INDEX_DIR) / file_name
    index_persistent_path = index_persistent_path.resolve().as_posix()
    lock_path = index_persistent_path + ".lock"
    log("Index path: " + os.path.abspath(index_persistent_path))

    with acquire_lock(lock_path):
        if os.path.exists(os.path.join(index_persistent_path, "index.faiss")):
            log("Index already exists, bypassing index creation")
            return index_persistent_path
        else:
            if not os.path.exists(index_persistent_path):
                os.makedirs(index_persistent_path)

        log("Building index")
        
        # Read text from CSV
        df = pd.read_csv(csv_path)
        texts = df[text_column].dropna()  # Ensure there are no NaN values in the text column

        segments = []
        for text in texts:
            segments.extend(split_text(text, chunk_size, chunk_overlap))

        log(f"Number of segments: {len(segments)}")

        index = FAISSIndex(index=faiss.IndexFlatL2(1536), embedding=OAIEmbedding())
        index.insert_batch(segments)

        index.save(index_persistent_path)

        log("Index built: " + index_persistent_path)
        return index_persistent_path

# Split the text into chunks with CHUNK_SIZE and CHUNK_OVERLAP as character count
def split_text(text, chunk_size, chunk_overlap):
    # Calculate the number of chunks
    num_chunks = max(0, (len(text) - chunk_overlap) // (chunk_size - chunk_overlap))

    # Split the text into chunks
    chunks = []
    for i in range(num_chunks):
        start = i * (chunk_size - chunk_overlap)
        end = start + chunk_size
        chunks.append(text[start:end])

    # Add the last chunk if there's remaining text
    last_start = num_chunks * (chunk_size - chunk_overlap)
    if last_start < len(text):
        chunks.append(text[last_start:])

    return chunks
