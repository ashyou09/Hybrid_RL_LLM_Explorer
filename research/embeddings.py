"""Sentence embeddings for shield S2: all-MiniLM-L6-v2, normalised to unit length.

Uses ``sentence-transformers`` when installed. Otherwise it runs the ONNX export of the
same model that ChromaDB (the v0 prototype's store) ships, downloaded once and checked
against ChromaDB's published SHA-256; needs only ``onnxruntime`` and ``tokenizers``.
"""

from __future__ import annotations

import hashlib
import tarfile
import urllib.request
from functools import lru_cache
from pathlib import Path

import numpy as np

ONNX_URL = "https://chroma-onnx-models.s3.amazonaws.com/all-MiniLM-L6-v2/onnx.tar.gz"
ONNX_SHA256 = "913d7300ceae3b2dbc2c50d1de4baacab4be7b9380491c27fab7418616a16ec3"
CACHE = Path.home() / ".cache" / "semantic_osmosis" / "all-MiniLM-L6-v2"


def _fetch_onnx() -> Path:
    folder = CACHE / "onnx"
    if (folder / "model.onnx").exists():
        return folder
    CACHE.mkdir(parents=True, exist_ok=True)
    archive = CACHE / "onnx.tar.gz"
    with urllib.request.urlopen(ONNX_URL, timeout=120) as resp:
        data = resp.read()
    if hashlib.sha256(data).hexdigest() != ONNX_SHA256:
        raise RuntimeError("embedding model download does not match its checksum")
    archive.write_bytes(data)
    with tarfile.open(archive) as tar:
        tar.extractall(CACHE, filter="data")
    archive.unlink()
    return folder


def _onnx_encoder():
    import onnxruntime
    from tokenizers import Tokenizer

    folder = _fetch_onnx()
    tokenizer = Tokenizer.from_file(str(folder / "tokenizer.json"))
    tokenizer.enable_truncation(max_length=256)
    tokenizer.enable_padding(pad_id=0, pad_token="[PAD]")
    session = onnxruntime.InferenceSession(str(folder / "model.onnx"),
                                           providers=["CPUExecutionProvider"])

    def encode(texts: list[str]) -> np.ndarray:
        enc = tokenizer.encode_batch(list(texts))
        ids = np.array([e.ids for e in enc], dtype=np.int64)
        mask = np.array([e.attention_mask for e in enc], dtype=np.int64)
        hidden = session.run(None, {"input_ids": ids, "attention_mask": mask,
                                    "token_type_ids": np.zeros_like(ids)})[0]
        vec = (hidden * mask[..., None]).sum(1) / mask.sum(1, keepdims=True)
        return vec / np.linalg.norm(vec, axis=1, keepdims=True)

    return encode


@lru_cache(maxsize=2)
def load_encoder(model_name: str = "all-MiniLM-L6-v2"):
    """Return ``encode(texts) -> unit vectors``; RuntimeError if no backend works."""
    try:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer(model_name)
        return lambda texts: model.encode(list(texts), normalize_embeddings=True)
    except Exception as first:   # not installed, or huggingface.co unreachable
        if model_name != "all-MiniLM-L6-v2":
            raise RuntimeError(f"Could not load embedding model {model_name}: {first}") from first
        try:
            return _onnx_encoder()
        except Exception as second:
            raise RuntimeError("The embedding shield needs sentence-transformers, or onnxruntime "
                               f"+ tokenizers and a one-time download ({second})") from second
