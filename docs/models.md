# Optional model experiments
Keep the offline CLI working. Create a separate environment with `python -m venv .venv`. Use its Python executable (.venv/Scripts/python.exe on Windows or .venv/bin/python on Linux/macOS). Review the linked tutorials in PLAN.md before selecting compatible packages and weights. Record model ID, revision, package versions, device and generation settings. Check licensing before commercial use, especially for the noncommercial NLLB-200 distilled 600M checkpoint.

## Qwen
Use the model's chat template with one record per request. Try this instruction with A and C.

> Use only the supplied check-in field. Return a JSON object with question, answer and evidence. If the field is null, return Unknown as the answer and null as evidence. Do not infer checkout or fees.

Parse the response with json.loads. Reject malformed output. Compare times with the source and inspect extra claims manually. Count unsupported answers separately from invalid JSON.

## NLLB
Use the English source code eng_Latn and Japanese target jpn_Jpan. Set the target token via forced_bos_token_id in the Transformers example. Save predictions separately from references. Run src.translation.flags on each pair and compare with a bilingual review. Compare Qwen on identical inputs. Include omitted fees, dates and names in the error log.

## Semantic retrieval
Replace binary word vectors with normalized sentence embeddings. Cache vectors by property ID and model revision. Use a FAISS flat inner-product index as an exact comparison. Verify identical top results with direct dot products, allowing ties. Keep the same eligibility rules.

## Supervised ranking
Use a larger, independently labeled dataset. Each row describes a query and candidate. Group rows by query, split whole queries before fitting, sort training rows by query ID and pass the group IDs to XGBRanker. Keep labels out of features. Compare NDCG at the same cutoff and report queries with no relevant candidates.
