<p align="center">
  <a href="#try-it-without-a-gpu"><img src="docs/images/banner.webp" alt="Docs over Priors. Read the docs, not your memory. SciPy 1.15 removed scipy.signal.daub: Ministral 3 8B still imports it and gets an ImportError, the adapter reads the note and passes." width="100%"></a>
</p>

<p align="center">
  <b>English</b> · <a href="README.tr.md">Türkçe</a>
</p>

<p align="center">
  <a href="https://huggingface.co/emreocell/docs-over-priors-ministral3-8b-lora"><img src="https://img.shields.io/badge/model-Hugging_Face-2b5fe0?style=flat-square&labelColor=0b0e14&logo=huggingface&logoColor=white" alt="Model on Hugging Face"></a>
  <a href="https://huggingface.co/datasets/emreocell/docs-over-priors-sft-data"><img src="https://img.shields.io/badge/dataset-6%2C979_rows-2b5fe0?style=flat-square&labelColor=0b0e14&logo=huggingface&logoColor=white" alt="Dataset: 6,979 rows"></a>
  <a href="https://emreocel.com/en/projects/docs-over-priors/"><img src="https://img.shields.io/badge/write--up-emreocel.com-2b5fe0?style=flat-square&labelColor=0b0e14" alt="Write-up on emreocel.com"></a>
  <a href="https://docs-over-priors.lovable.app"><img src="https://img.shields.io/badge/site-lovable.app-2b5fe0?style=flat-square&labelColor=0b0e14" alt="Project site on lovable.app"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-2b5fe0?style=flat-square&labelColor=0b0e14" alt="License: Apache 2.0"></a>
</p>

<p align="center">
  <a href="#one-prompt-two-answers">Example</a> ·
  <a href="#results">Results</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#try-it-without-a-gpu">Try it</a> ·
  <a href="#reproduce-the-numbers">Reproduce</a> ·
  <a href="#limits">Limits</a>
</p>

Libraries change. Code models remember the old version, and often write it even when the new documentation is right there in the prompt.

**Docs over Priors** trains that habit away. It is a small adapter for Ministral 3 8B, together with everything that made it: the task generator, the training data, the evaluation and the side effects it caused.

## One prompt, two answers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/example-dark.webp">
  <img src="docs/images/example-light.webp" alt="Both models are told that scipy.signal.daub was removed in SciPy 1.15.0. Ministral 3 8B imports it at the top of the file and fails with an ImportError. With the adapter, the code opens with a comment that names the change and returns the right answer." width="100%">
</picture>

Both answers are real, and so are the results under them. The task was to report whether the old function still exists.

## Results

An answer counts only if it passes hidden tests on the new version of the library **and** fails them on the old one. Code that would have worked anyway proves nothing about reading the documentation. The measure is called UPass and comes from [CodeUpdateArena](https://arxiv.org/abs/2407.06249).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/results-dark.webp">
  <img src="docs/images/results-light.webp" alt="Gains, base model to adapter: CodeUpdateArena test half 42.2 to 55.8 percent, fresh tasks from release notes 46.1 to 58.9 percent, same docs-first prompt for both 51.4 to 60.2 percent. Costs: harmful requests it helped with 18.3 to 21.0 percent, harmless requests it refused 26.7 to 45.3 percent, parallel function calls it got right 50.5 to 24.0 percent." width="100%">
</picture>

On CodeUpdateArena the gain is 13.6 points, with a 95% confidence interval of 9.6 to 17.5. A second adapter with another random seed gained 12.1. Training twice more from scratch gave 58.0% and 56.7%.

A prompt that tells the model to put the documentation first helps too. Under that same prompt the adapter still stays 8.8 points ahead.

The costs are real as well. A model that trusts its documentation also trusts documentation that lies, so the training data has rows that teach it to ignore planted notes. Without those rows it followed 28.8% of them, against 20.8% for the base model. With them it is level with the base. See [Limits](#limits).

## How it works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/flow-dark.webp">
  <img src="docs/images/flow-light.webp" alt="A documented API change becomes a task with hidden tests. Candidate answers come from the model itself and two teacher models. Each runs against the old and the new version, and is kept only if it fails on the old and passes on the new. With safety, planted-note and refusal rows this makes 6,979 rows, and one LoRA training of about 40 minutes on an H100." width="100%">
</picture>

About three quarters of the training answers come from the base model or an earlier version of this adapter, the rest from two open teacher models. The base model already follows the documentation some of the time, and the double run finds those moments.

## Try it without a GPU

Generate tasks of your own. Each one has a changed API, its documentation, hidden tests, and two solutions: one that reads the documentation and one that trusts its memory. You need [uv](https://docs.astral.sh/uv/).

```sh
uv run python -m docs_over_priors.build --split eval --n 8 --out tasks.jsonl
```

A task is written only after its careful solution passed and its careless one failed. It takes about a minute.

## Reproduce the numbers

Both commands run on one GPU inside the public [Halo](https://github.com/whitecircle/halo) image `public.ecr.aws/whitecircle/halo:hopper-1.3.0`, from the root of this repository, without any token.

**Evaluate** the adapter, then the base model:

```sh
python -m docs_over_priors.judge --model emreocell/docs-over-priors-ministral3-8b-lora --half test --seeds 0 1 2
python -m docs_over_priors.judge --model mistralai/Ministral-3-8B-Instruct-2512-BF16 --half test --seeds 0 1 2
```

Expect 55.8% and 42.2%. This takes about half an hour on an H100. Other GPUs move both numbers by a few points, so compare the two inside one run.

**Train** it again, in about 40 minutes:

```sh
bash competition/train.sh
```

The script downloads the data, rebuilds the training file and refuses to start if a single byte differs.

> [!WARNING]
> Evaluation runs code that a model wrote. Use a machine without anything private on it.

## What is in here

| | |
| --- | --- |
| [`catalog`](docs_over_priors/catalog), [`pool`](docs_over_priors/pool), [`build`](docs_over_priors/build) | Generate API changes and tasks: renamed functions, swapped arguments, flipped defaults and more |
| [`realchange`](docs_over_priors/realchange), [`natural`](docs_over_priors/natural) | Tasks from real changes, taken from release notes |
| [`harness`](docs_over_priors/harness) | Runs untrusted code against the old and the new version |
| [`data_pipeline`](docs_over_priors/data_pipeline), [`distill`](docs_over_priors/distill), [`release`](docs_over_priors/release) | From sampled answers to the published training file |
| [`injection`](docs_over_priors/injection), [`safetyreplay`](docs_over_priors/safetyreplay), [`selectivity`](docs_over_priors/selectivity) | Measure the side effects, and the data against them |
| [`eval`](docs_over_priors/eval), [`judge.py`](docs_over_priors/judge.py) | Benchmarks and paired statistics |
| [`anywhere`](docs_over_priors/anywhere), [`modal`](docs_over_priors/modal), [`brev`](docs_over_priors/brev), [`hf_jobs`](docs_over_priors/hf_jobs) | Run it on your own GPU, or on a rented one |
| [`competition/artifacts`](competition/artifacts) | The result files behind the numbers, with the plans written before the runs |

Run the tests with `uv run pytest -n 6`. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Limits

- **More harmful help.** On 300 unseen harmful requests the adapter helped with 63, the base model with 55. A second run gave 60 and 54, which is within noise. The first run stays the stated cost.
- **More refusals.** Behind a block of documentation it refuses harmless requests that sound sensitive more often: 45.3% against 26.7%.
- **Fewer parallel function calls.** 24.0% against 50.5% on BFCL, mostly because it wraps the answer in a code block.
- **Not a defence.** Do not feed it documentation you do not trust.
- **Overlap.** No training row documents an API that CodeUpdateArena tests. The fresh tasks are new, but 37 of their 360 APIs also appear in training rows.
- **Bigger models do better.** On the fresh tasks, four larger hosted models scored between 66.5% and 86.6%, against 58.9% here.
- **No new knowledge.** The changes it was trained on are older than the base model itself. The numbers show that it relies on the documentation, not that it learned new facts.
- **Fewer hedges.** Part of the gain comes from no longer writing code that handles both versions.
- **Python only**, and mostly the standard library, NumPy, pandas, SciPy and scikit-learn.

The [model card](https://huggingface.co/emreocell/docs-over-priors-ministral3-8b-lora) has every number, including the rules that failed.

## Credits

Built by [Emre Öcel](https://emreocel.com) for White Circle's Halo Competition in December 2026, with Claude Code writing most of the code. The decision rules for the final experiments were written down before the results; [exceptions are marked](competition/artifacts/round3_PREREG.md).

It stands on [Halo](https://github.com/whitecircle/halo) for training, [CodeUpdateArena](https://github.com/leo-liuzy/CodeUpdateArena) for the measure, and [Ministral 3 8B](https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16) for the model. The training data credits its sources in the [notice](docs_over_priors/release/NOTICE.txt).

[Apache 2.0](LICENSE)
