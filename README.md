# PII redaction benchmark kit

Rerun euRedact's PII redaction benchmark yourself, on a sample of 156 synthetic documents, with the same
harness, configurations and scorer we used, and compare your numbers with ours.

The documents are a sample of three held-out sets, 52 from each (IT-1560, HR-1560 and MED-1560: IT, HR and medical
documents in 26 European languages, 2 per language per set), drawn by a fixed rule (`manifest/sets.json`). Every
document is synthetic: no real person, no customer data.

**New in this edition:**
- **26 languages, 4,680 documents:** Bulgarian, Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French,
  German, Greek, Hungarian, Icelandic, Irish, Italian, Latvian, Lithuanian, Maltese, Norwegian, Polish, Portuguese,
  Romanian, Slovak, Slovenian, Spanish and Swedish, 180 documents each. Our full-set figures cover all 4,680.
- **A smaller share made public:** 156 documents, 2 per language per set. For the six languages of the earlier kits
  the 2 are drawn only from documents those kits already published, so this kit makes public only documents of the
  twenty added languages (120).
- **Tabularis eu-pii-safeguard and Philter** are among the systems.
- **euRedact:** the SDK is `euredact` 1.2.0, and the model release named below.

## Our scores

F2 (recall weighted twice as much as precision, because a missed item leaks while an extra one only costs
readability), binary, overlap matching, from each set's own `score.py`:

| System | IT-1560 sample | HR-1560 sample | MED-1560 sample | IT-1560 full | HR-1560 full | MED-1560 full |
|---|---|---|---|---|---|---|
| euRedact | 0.944 | 0.943 | 0.891 | 0.941 | 0.938 | 0.892 |
| bards.ai v3 | 0.802 | 0.660 | 0.426 | 0.780 | 0.698 | 0.462 |
| Mistral Small 4 | 0.667 | 0.616 | 0.456 | 0.645 | 0.609 | 0.462 |
| GLiNER2-PII | 0.830 | 0.790 | 0.487 | 0.819 | 0.783 | 0.520 |
| MS Presidio | 0.651 | 0.537 | 0.497 | 0.640 | 0.586 | 0.494 |
| OpenAI Privacy Filter | 0.452 | 0.349 | 0.243 | 0.445 | 0.385 | 0.252 |
| Mistral Large 4 | 0.963 | 0.935 | 0.854 | 0.956 | 0.928 | 0.866 |
| Tabularis eu-pii-safeguard | 0.624 | 0.529 | 0.424 | 0.599 | 0.541 | 0.426 |
| Philter | 0.477 | 0.477 | 0.386 | 0.497 | 0.483 | 0.391 |

euRedact was measured on 2026-12-09 against the production service, with the public SDK `euredact` 1.2.0 and the model release of 2026-12-08.

"Sample" is our run scored on exactly the documents in this kit; "full" is the same run on all 1,560 documents of the
set. Per-set details, with precision, recall, Art. 9/10 recall and the leak view, are in `results/our_scores.json`.
With 52 documents per set, two per language, the sample figures move much more than the full-set ones; compare a
system's sample score with ours on the same documents, not with its full-set score.

## Full-set results: all 4,680 documents

The same runs over the three full sets together (IT-1560, HR-1560 and MED-1560), best first. Scored the same way:
binary, overlap matching. **Art. 9/10 recall** covers the special categories of the GDPR (health, religion, sexual
orientation, trade union membership and the like) and criminal records, where a leak costs the most. **Items leaked**
counts gold items that a system's redaction leaves fully or mostly readable (under 75% of their characters covered).

| System | F2 | Precision | Recall | Art. 9/10 recall | Items leaked |
|---|---|---|---|---|---|
| euRedact | **0.920** | 0.874 | 0.932 | 0.799 | 8.5% |
| Mistral Large 4 | **0.911** | 0.959 | 0.900 | 0.689 | 12.1% |
| GLiNER2-PII | **0.692** | 0.829 | 0.665 | 0.043 | 35.3% |
| bards.ai v3 | **0.630** | 0.943 | 0.582 | 0.015 | 44.4% |
| MS Presidio | **0.566** | 0.671 | 0.545 | 0.251 | 51.3% |
| Mistral Small 4 | **0.562** | 0.742 | 0.530 | 0.108 | 48.6% |
| Tabularis eu-pii-safeguard | **0.513** | 0.895 | 0.463 | 0.093 | 63.3% |
| Philter | **0.453** | 0.376 | 0.477 | 0.168 | 62.4% |
| OpenAI Privacy Filter | **0.351** | 0.672 | 0.313 | 0.013 | 69.3% |

Where the leaks are: the share of items leaked in each group of data types, over the same 4,680 documents. Names,
contact details and identifiers are items a single pattern or name can catch; the special categories and criminal
offences are phrases ("was treated for depression", "a conviction for fraud"), which euRedact and Mistral Large 4
find most of and the other systems mostly miss.

| Data type group | Items | euRedact | Mistral Large 4 | GLiNER2-PII | bards.ai v3 | MS Presidio | Mistral Small 4 | Tabularis eu-pii-safeguard | Philter | OpenAI Privacy Filter |
|---|---|---|---|---|---|---|---|---|---|---|
| Names | 42,399 | 1.7% | 2.2% | 11.1% | 9.4% | 14.8% | 37.1% | 60.2% | 35.1% ‡ | 50.2% ‡ |
| Email and phone | 7,375 | 0.3% | 0.8% | 0.6% | 0.8% | 2.5% | 5.6% | 44.8% | 7.1% | 10.6% |
| Addresses and places | 13,578 | 2.7% | 10.5% | 9.2% | 11.6% | 33.0% | 15.6% | 18.3% | 84.3% | 71.8% ‡ |
| Dates of birth | 1,687 | 0.3% | 0.4% | 0.1% | 0.4% | 18.4% | 1.9% | 3.3% | 13.8% | 32.5% |
| Government ids | 4,187 | 1.6% | 5.0% | 26.2% ‡ | 4.0% | 49.7% | 5.4% | 7.4% ‡ | 51.6% ‡ | 41.8% † |
| Financial | 11,515 | 2.8% | 1.1% | 16.8% | 64.5% | 85.1% ‡ | 34.6% | 77.9% | 49.5% | 89.2% ‡ |
| Network ids and URLs | 4,319 | 0.3% | 2.0% | 35.8% ‡ | 20.3% | 3.4% | 17.2% | 33.5% | 5.3% | 33.3% ‡ |
| Secrets | 731 | 9.0% | 10.0% | 26.9% | 43.2% | 40.1% | 16.7% | 25.2% | 98.6% † | 33.1% |
| Other ids | 6,103 | 12.4% | 1.0% | 25.3% ‡ | 14.5% ‡ | 48.8% | 10.3% | 16.4% ‡ | 47.0% † | 48.8% ‡ |
| Job titles | 15,346 | 5.1% | 3.9% | 24.8% | 86.5% | 94.0% † | 78.8% | 83.7% | 99.9% † | 97.0% † |
| Special categories (Art. 9) | 32,892 | 24.8% | 38.3% | 98.2% † | 99.6% | 91.7% | 94.5% | 97.3% ‡ | 99.6% † | 99.5% † |
| Criminal offences (Art. 10) | 1,731 | 44.1% | 62.1% | 100.0% † | 100.0% | 97.1% | 98.8% | 100.0% † | 99.8% † | 99.8% † |
| **All** | 141,863 | **8.5%** | **12.1%** | **35.3%** | **44.4%** | **51.3%** | **48.6%** | **63.3%** | **62.4%** | **69.3%** |

† the group is not in the system's documented type list; ‡ only some of its types are. Those items still leak in a
real document, so they count here as in every other table. Mistral's models are given every type in their prompt, and
euRedact's guideline is the gold's, so neither is marked.

F2 per language, pooled over the three sets (180 documents per language), systems in the order of the table above:

| Language | euRedact | Mistral Large 4 | GLiNER2-PII | bards.ai v3 | MS Presidio | Mistral Small 4 | Tabularis eu-pii-safeguard | Philter | OpenAI Privacy Filter |
|---|---|---|---|---|---|---|---|---|---|
| Bulgarian | 0.933 | 0.923 | 0.696 | 0.667 | 0.519 | 0.553 | 0.524 | 0.423 | 0.353 |
| Croatian | 0.933 | 0.912 | 0.678 | 0.651 | 0.579 | 0.589 | 0.511 | 0.469 | 0.397 |
| Czech | 0.927 | 0.917 | 0.692 | 0.616 | 0.497 | 0.548 | 0.518 | 0.404 | 0.357 |
| Danish | 0.918 | 0.911 | 0.694 | 0.601 | 0.573 | 0.576 | 0.480 | 0.412 | 0.326 |
| Dutch | 0.918 | 0.900 | 0.714 | 0.632 | 0.664 | 0.552 | 0.495 | 0.417 | 0.451 |
| English | 0.926 | 0.912 | 0.720 | 0.661 | 0.655 | 0.564 | 0.538 | 0.539 | 0.460 |
| Estonian | 0.914 | 0.908 | 0.694 | 0.642 | 0.499 | 0.585 | 0.467 | 0.464 | 0.353 |
| Finnish | 0.897 | 0.912 | 0.651 | 0.593 | 0.549 | 0.540 | 0.438 | 0.476 | 0.247 |
| French | 0.930 | 0.916 | 0.694 | 0.635 | 0.650 | 0.557 | 0.534 | 0.490 | 0.478 |
| German | 0.934 | 0.910 | 0.702 | 0.630 | 0.670 | 0.563 | 0.519 | 0.484 | 0.487 |
| Greek | 0.914 | 0.913 | 0.691 | 0.648 | 0.499 | 0.549 | 0.557 | 0.368 | 0.169 |
| Hungarian | 0.910 | 0.897 | 0.709 | 0.645 | 0.519 | 0.582 | 0.540 | 0.374 | 0.333 |
| Icelandic | 0.892 | 0.900 | 0.684 | 0.554 | 0.466 | 0.552 | 0.478 | 0.395 | 0.087 |
| Irish | 0.865 | 0.892 | 0.624 | 0.581 | 0.514 | 0.585 | 0.530 | 0.457 | 0.159 |
| Italian | 0.932 | 0.930 | 0.698 | 0.650 | 0.622 | 0.556 | 0.535 | 0.484 | 0.477 |
| Latvian | 0.933 | 0.916 | 0.704 | 0.644 | 0.471 | 0.560 | 0.502 | 0.398 | 0.200 |
| Lithuanian | 0.927 | 0.907 | 0.705 | 0.635 | 0.553 | 0.548 | 0.508 | 0.421 | 0.218 |
| Maltese | 0.904 | 0.908 | 0.631 | 0.626 | 0.545 | 0.594 | 0.513 | 0.483 | 0.323 |
| Norwegian | 0.910 | 0.905 | 0.690 | 0.623 | 0.578 | 0.561 | 0.461 | 0.461 | 0.343 |
| Polish | 0.923 | 0.901 | 0.701 | 0.602 | 0.640 | 0.569 | 0.509 | 0.433 | 0.388 |
| Portuguese | 0.938 | 0.914 | 0.714 | 0.650 | 0.609 | 0.536 | 0.555 | 0.548 | 0.438 |
| Romanian | 0.935 | 0.923 | 0.706 | 0.642 | 0.646 | 0.572 | 0.536 | 0.510 | 0.388 |
| Slovak | 0.930 | 0.913 | 0.693 | 0.649 | 0.489 | 0.553 | 0.516 | 0.431 | 0.378 |
| Slovenian | 0.925 | 0.931 | 0.723 | 0.652 | 0.586 | 0.575 | 0.527 | 0.426 | 0.362 |
| Spanish | 0.933 | 0.923 | 0.682 | 0.643 | 0.599 | 0.555 | 0.561 | 0.527 | 0.479 |
| Swedish | 0.918 | 0.898 | 0.695 | 0.619 | 0.537 | 0.535 | 0.475 | 0.451 | 0.370 |

### Accuracy against speed and cost

In both charts the best systems are top right. F2 on the vertical axis; time per request and cost per 1,000
documents on logarithmic horizontal axes (each gridline is ten times the next), slower and dearer to the left. Both
are drawn from the tables below.

![F2 against time per request, per system](assets/accuracy-speed.png)

![F2 against cost per 1,000 documents at three monthly volumes, per system](assets/accuracy-cost.png)

**Time per request**, from sending a document to receiving its answer, as our harness measured it (Q1, median and Q3),
with totals left out: they depend on how many requests are sent at once, and on the machine. euRedact's figures are
from its run on all 4,680 documents. The other systems' are from their runs on the 1,800 documents of an earlier
edition of these sets (10 languages, 2026-11-27/28): on the 4,680 edition they reused their answers on the documents
it shares with earlier editions and ran the rest under conditions whose timing says nothing about the tool (a rented
GPU abroad, Mistral Large 4 at 16 requests at once). Their cost per document comes from the same runs.

| System | Q1 | Median | Q3 | Requests at once | Ran on |
|---|---|---|---|---|---|
| MS Presidio | 0.1 s | 0.2 s | 0.3 s | 1 | local CPU (4 CPUs) |
| OpenAI Privacy Filter | 0.3 s | 0.7 s | 0.9 s | 1 | rented GPU (one L40S) |
| Philter | 0.6 s | 1.1 s | 1.8 s | 1 | local CPU (4 CPUs), Philter's container |
| bards.ai v3 | 1.7 s | 2.4 s | 3.6 s | 1 | local CPU (4 CPUs) |
| Mistral Small 4 | 2.0 s | 2.7 s | 3.5 s | 4 | Mistral's API |
| GLiNER2-PII | 2.7 s | 3.5 s | 4.7 s | 1 | local CPU (4 CPUs) |
| Tabularis eu-pii-safeguard | 3.1 s | 4.1 s | 5.5 s | 1 | local CPU (4 CPUs) |
| euRedact | 3.7 s | 5.0 s | 7.0 s | 4 | euRedact's production cloud, through the SDK |
| Mistral Large 4 | 112.6 s | 161.8 s | 222.3 s | 8 | Mistral's API; reasons before answering (its default effort) |

**Cost per 1,000 documents**, at the monthly volumes euRedact's three plans cover (the tokens each plan includes at
the plans' own estimate of 2,000 tokens per page). Above that, euRedact is an enterprise contract. The managed APIs
cost their usage price, with nothing to host or maintain: euRedact the plan fee, Mistral the tokens our runs used at
its list prices. The self-hosted tools have no licence fee; they pay for a machine only while it works (a 4-vCPU EU
cloud machine at €0.10 an hour, or a GPU at €0.58 an hour), which suits batch work, plus two hours a month of
maintenance and incidents at €87.50 an hour. These are our assumptions, stated so you can change them; the fixed
monthly upkeep is what makes a self-hosted tool dear at low volume and cheap at high volume.

| System | 5,000 a month (Starter) | 30,000 a month (Professional) | 100,000 a month (Scale) | Basis |
|---|---|---|---|---|
| Mistral Small 4 | €0.48 | €0.48 | €0.48 | 1,595 input and 536 output tokens per document at €0.13 and €0.51 per million |
| MS Presidio | €35.0 | €5.84 | €1.76 | self-hosted: €175 a month of upkeep plus the machine while working (0.2 s per document at €0.10 an hour) |
| Philter | €35.0 | €5.86 | €1.78 | self-hosted: €175 a month of upkeep plus the machine while working (1.1 s per document at €0.10 an hour) |
| bards.ai v3 | €35.1 | €5.90 | €1.82 | self-hosted: €175 a month of upkeep plus the machine while working (2.4 s per document at €0.10 an hour) |
| GLiNER2-PII | €35.1 | €5.93 | €1.85 | self-hosted: €175 a month of upkeep plus the machine while working (3.5 s per document at €0.10 an hour) |
| Tabularis eu-pii-safeguard | €35.1 | €5.95 | €1.86 | self-hosted: €175 a month of upkeep plus the machine while working (4.1 s per document at €0.10 an hour) |
| OpenAI Privacy Filter | €35.1 | €5.95 | €1.87 | self-hosted: €175 a month of upkeep plus the GPU while working (0.7 s per document at €0.58 an hour) |
| euRedact | €15.8 | €8.30 | €7.49 | the plan's monthly fee: Starter €79, Professional €249, Scale €749 |
| Mistral Large 4 | €22.7 | €22.7 | €22.7 | 1,561 input and 12,178 output tokens per document at €0.60 and €1.79 per million |

## Rerun it

```bash
cd bench
python -m venv .venv && . .venv/bin/activate
pip install -e ".[test]"                     # the harness and its tests
export BENCH_DATA_DIR="$(cd ../data && pwd)"
pytest -q                                    # offline checks
bench run --system gold --set it1560          # sanity check: the gold scores 1.000
```

Then one system at a time, per set (`it1560`, `hr1560`, `med1560`):

| System | Install | Run | Then |
|---|---|---|---|
| euRedact | `pip install -e ".[euredact]"`, `export EUREDACT_API_KEY=...` | `bench run --system euredact --set it1560` | |
| MS Presidio | `pip install -e ".[presidio]"` and the spaCy models `en_core_web_lg fr_core_news_lg de_core_news_lg nl_core_news_lg pl_core_news_lg da_core_news_lg`, plus those `config/presidio/tuned.yaml` names for the other languages | `bench run --system presidio --config tuned --set it1560` | |
| GLiNER2-PII | `pip install -e ".[encoders]"` (downloads the model on first use) | `bench run --system gliner2 --config v14 --set it1560` | `bench derive --run runs/<that run> --config v14_scoped` |
| bards.ai v3 | `pip install -e ".[encoders]"` | `bench run --system bards_v3 --set it1560` | `bench derive --run runs/<that run> --config scoped14` |
| Mistral Small 4 | `export MISTRAL_API_KEY=...` (paid, a few cents for the sample) | `bench run --system mistral_small_4 --config v14 --set it1560` | |
| Mistral Large 4 | `export MISTRAL_API_KEY=...` (paid: it reasons before answering, about 3 minutes and €0.02–0.03 per document, so roughly €4 for the sample) | `bench run --system mistral_large_4 --config v14 --set it1560 --workers 8` | |
| Tabularis eu-pii-safeguard | `pip install -e ".[encoders]"` | `bench run --system tabularis --set it1560` | `bench derive --run runs/<that run> --config scoped14` |
| Philter | Docker: `docker run -d -p 127.0.0.1:18080:8080 -e PHILTER_BOOTSTRAP_API_KEY=<a key> -e PHILTER_ENCRYPTION_KEY=<a key> philterd/philter:4.0.1@sha256:b20f9f607cce6ae7449b42365af4955ded5603d2eaeb42c0a0937dad3df1ded9`, then `export PHILTER_API_KEY=<the same key>`; the harness installs the policy `config/philter/all.json` | `bench run --system philter --set it1560` | `bench derive --run runs/<that run> --config scoped14` |
| OpenAI Privacy Filter | `pip install -e ".[openai]"`, then the checkpoint at the revision we used: `python -c "from huggingface_hub import snapshot_download; snapshot_download('openai/privacy-filter', revision='7ffa9a043d54d1be65afb281eddf0ffbe629385b', allow_patterns=['original/*'], local_dir='$BENCH_DATA_DIR/models/openai-privacy-filter')"` | `bench run --system openai_pf --set it1560` (CPU; slow, about a minute per document) | `bench derive --run runs/<that run> --config scoped14` |

Each run writes a folder under `runs/` with the raw responses, predictions, `score.json` and `meta.json` (versions,
hardware, timing). The local systems (MS Presidio, GLiNER2-PII, bards.ai v3, Tabularis, Philter) should reproduce our
sample scores exactly: rerun inside this kit on a 4-CPU machine, all five matched `results/our_scores.json` to four
decimals on every set. OpenAI Privacy Filter is the exception: our run used a GPU, and on CPU or another GPU its
arithmetic differs slightly (in our checks a few documents in ten came out differently by a span or two, moving F2 by at most 0.004). The
cloud systems can differ slightly: a service may update its model or its processing; our run dates are in
`results/our_scores.json`.

## How each system is set up

- **euRedact:** the public SDK (`euredact` 1.2.0) in cloud mode, called as a customer calls it; one country per
  document from its language. Nothing switched off (the guideline tags job titles and amounts).
- **MS Presidio:** `presidio-analyzer` with spaCy's large model per language and `config/presidio/tuned.yaml`:
  recognizers for EU identifiers, labelled values, EU phone regions, multilingual context and Art. 9/10 term lists,
  a city list, threshold 0.4. As shipped, Presidio barely handles EU text; this configuration stands in for about a
  week of a team's work, done on other documents than these. The tuning covers English, French, German, Dutch and
  Polish; the other languages get spaCy's model for the language where spaCy has one (else its multilingual NER
  model) and the generic recognizers, without language-specific tuning, so their scores are a floor.
- **GLiNER2-PII:** `fastino/gliner2-privacy-filter-PII-multi`, the model card's 42 labels plus `job_title` and
  `money_amount`, threshold 0.5, 512-token windows; dates other than birth dates switched off.
- **bards.ai v3:** `bardsai/eu-pii-anonimization-multilang-v3`, decoded as its model card's `pii_detector.py` (512-token
  windows, 128 overlap); dates other than birth dates switched off.
- **Mistral Small 4:** `mistral-small-2603` via Mistral's API, temperature 0, structured output, a generic prompt with 34
  types (`prompts/pii_types_v14.md`); the harness finds each quoted value in the text.
- **Mistral Large 4:** `mistral-large-4-0` via Mistral's API with the same prompt, structured output and temperature
  0 as Mistral Small 4, plus top_p 1 (the model requires it with temperature 0). It reasons before answering (about
  12,000 output tokens per document); the harness reads the answer, not the reasoning.
- **OpenAI Privacy Filter:** `openai/privacy-filter` (revision 7ffa9a0) with OpenAI's reference package `opf` (commit
  f7f00ca): Viterbi decoding at the checkpoint's default operating point, whole documents. Its eight types are person,
  address, email, phone, URL, date, account number and secret; the model card describes it as primarily English.
  Nothing switched off.
- **Tabularis eu-pii-safeguard:** `tabularisai/eu-pii-safeguard` (revision de0c140), an XLM-RoBERTa-large token
  classifier with 42 types, 256-token windows with 64 overlap; titles, gender, age, country, state, currency and
  coordinates switched off.
- **Philter:** Philterd's Philter 4.0.1 (Apache-2.0), self-hosted from its Docker image, spans from its
  `/api/explain` endpoint; the policy `config/philter/all.json` sets every built-in identifier to redact, plus its
  default English person model at threshold 0.9. Nothing switched off.

The scoped rule is the same for every system: a native type is switched off only when the guideline never tags it,
and then only its spans that touch no gold are dropped.

## What the numbers mean

- **F2 / F1 / precision / recall:** binary (was a span redacted at all), overlap matching (one shared character
  counts), from `score.py`.
- **Art. 9/10 recall:** the share of GDPR special-category and criminal-offence spans that were redacted.
- **Leaked:** a gold span with under 75% of its letters and digits redacted (`bench/bench/leaks.py`).
- **Over-redaction:** a redacting span that touches no gold span to redact.

The guideline every set was annotated under is in `data/<set>/guideline.md`.

## Checking the full sets: the manifest

`manifest/<set>.jsonl` lists every document of the three full sets (4,680), with no text: its id, language, genre, the
sha256 of its text, and its gold annotations as offsets, types and a sha256 of each annotated span. `manifest/sets.json`
holds the sha256 of each complete `gold.jsonl` and release archive. Shown any document of a full set, you can check its
text and every annotation against these hashes: the full-set figures above were computed on exactly these documents
and this gold.

## Checking our full-set results

The full-set scores come from our predictions on all 4,680 documents, which this kit does not publish. For each system
and set, `results/our_scores.json` holds a commitment to them (`full_set_predictions`): the sha256 of the predictions
file, its number of lines, the hash of the configuration that produced it, and the sha256 of the gold it was scored
against (the same as in `manifest/sets.json`). Shown a predictions file later, for example as a trusted party under
NDA, anyone can check it against that hash and score it with the set's own `score.py` on the full gold, using this
kit's labels file for the type mapping:

```bash
sha256sum <system>.pred.jsonl     # must equal full_set_predictions.pred_jsonl_sha256
python <full set>/scripts/score.py --tool <tool> --labels bench/config/labels/<set>.json --json out.json \
    <full set>/gold.jsonl <system>.pred.jsonl
```

`<tool>` is the system's `tool` in `bench/config/systems.yaml`. The binary overlap precision and recall in `out.json`
give exactly the full-set F2 above. The commitment is fixed at publication; it cannot be fitted afterwards.

## Licence

[PolyForm Internal Use 1.0.0](LICENSE.md): you may use and change this kit, code and data, for your organisation's
internal purposes, including evaluating PII tools and checking these results. You may not distribute it. This is
source-available, not open source. The models the harness downloads come under their own licences. One adapter
contains code ported from Apache-2.0 sources: see `THIRD_PARTY_NOTICES.md`.
