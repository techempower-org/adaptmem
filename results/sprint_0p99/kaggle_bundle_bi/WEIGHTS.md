# `ft-300-base/`: the weights are not in this repository

`ft-300-base/` holds the model's config, tokenizer, pooling and sentence-transformers
metadata, and its model card. It has **no weight file** (no `model.safetensors`, `*.bin`,
`*.pt` or `*.onnx`), so it is not a loadable checkpoint: a benchmark pointed at this
directory cannot measure the fine-tuned encoder. `.gitignore` does not exclude weights; the
file was never committed. `train_biencoder_ftv4.ipynb` expects the complete directory,
about 87 MB, as part of the Kaggle input dataset `chat-ce-bi-ftv4`, and that dataset is
where a complete copy would come from. Who can fetch it is not recorded here: the dataset is the
original author's, and its visibility on Kaggle is not stated in this repository.

Without the weights the notebook does not stop at its own check: that check (cell 2) looks only
for `ft-300-base/config.json`, which this copy has, so the run goes on to
`SentenceTransformer(FT300)` in cell 4, where loading a model with no weight file is expected to
raise rather than train (not run here).

What the model card in `ft-300-base/README.md` itself states: base
`sentence-transformers/all-MiniLM-L6-v2`, loss `MultipleNegativesRankingLoss`,
`dataset_size:565`, and conversational example sentences.

## Not the same artifact as `minilm-lme-ft-300`

The `Makefile` (`MODEL_300`), the README's direct-evaluation example and
`benchmarks/structural_memory_eval/chunk_strategy_ablation_ft300.py` name a different
model, `minilm-lme-ft-300`, whose path is on the original author's machine and which is
not in this repository either. `PROGRESS.md` lists it as "FT-300 (metis-pair)", 300 train /
200 test, the source of `benchmarks/results_ft300_direct.json`. Two reports about it came from the issue tracker:

- the Hugging Face id `nakata-app/minilm-lme-ft-300` cannot be fetched. Checked 2026-12-19:
  huggingface.co/nakata-app is 404 (no such account); the model id answers 401, Hugging Face's
  reply for a missing or private repo. So the numbers in `results_ft300_direct.json` cannot be
  reproduced without the original weights;
- despite the "lme" in its name, its model card's example sentences are code and scientific
  text, consistent with the metis-pair corpus rather than LongMemEval (as reported; the card
  cannot be read now, so this is not re-checked).

Reproducing either model needs its weights from the original author, or a retrain from a
committed pair set and seed; neither is in this repository.
