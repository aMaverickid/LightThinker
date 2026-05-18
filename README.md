<div align="center">
<h1 align="center"> 👉 LightThinker 👈 </h1>
<b>LightThinker: Thinking Step-by-Step Compression</b>

[![Awesome](https://awesome.re/badge.svg)](https://github.com/zjunlp/LightThinker)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
![](https://img.shields.io/github/last-commit/zjunlp/LightThinker?color=green)

<p align="center">
  <a href="https://arxiv.org/abs/2502.15589">📄arXiv</a> •
  <a href="https://x.com/zxlzr/status/1894729164609208338">𝕏 Blog</a> •
  <a href="https://huggingface.co/collections/zjunlp/lightthinker-67f9faaaa518f2e00b17386b">🤗 Huggingface</a>
</p>

</div>

<div align="center" style="width: 100%;">
  <img src="assets/intro.jpg" alt="Introduction Image" style="width: 100%; max-width: 100%; height: auto;">
</div>




## Table of Contents

- 🔔[News](#news)
- 👀[Overview](#overview)
- 📁[Repository Structure](#repository-structure)
- 💡[LightThinker](#lightthinker)
  - 🔧[Installation](#installation)
  - 🏃[Quick Start](#quick-start)
- 🚀[LightThinker++ — General Reasoning](#lightthinker--general-reasoning)
- 🌐[LightThinker++ — Agentic Reasoning](#lightthinker--agentic-reasoning)
- 🎁[Acknowledgement](#acknowledgement)
- 🚩[Citation](#citation)

## 🔔News

- **[2026-03]** We release a new paper: "[LightThinker++: From Reasoning Compression to Memory Management](http://arxiv.org/abs/2604.03679)".

- **[2025-08]** Our paper "[LightThinker: Thinking Step-by-Step Compression](https://arxiv.org/abs/2502.15589)" has been accepted to EMNLP 2025.

- **[2025-02]** We release a new paper: "[LightThinker: Thinking Step-by-Step Compression](https://arxiv.org/abs/2502.15589)".



## 👀Overview

LLMs have shown remarkable performance in complex reasoning tasks, but their efficiency is hindered by the substantial memory and computational costs associated with generating lengthy thought traces.

We propose the **LightThinker family** to address this challenge, inspired by human cognitive processes of compressing and selectively recalling information:

- **LightThinker** enables LLMs to dynamically compress intermediate thoughts into compact representations during reasoning, discarding the original reasoning chains to significantly reduce the number of tokens stored in the context window. This is achieved by training the model on when and how to perform compression through data construction, mapping hidden states to condensed gist tokens, and creating specialized attention masks.

- **LightThinker++** evolves this further by introducing Explicit Adaptive Memory Management. Rather than relying solely on implicit compression, the model actively manages its own context via explicit memory primitives. This enables reversible, adaptive context control for both complex reasoning and long-horizon agentic tasks.

Together, the LightThinker family enables LLMs to reason deeper, longer, and more efficiently.

## 📁Repository Structure

Each method lives in its own self-contained folder so it can be used independently:

```
LightThinker/
├── LightThinker/            # LightThinker (paper #1) — implicit compression via gist tokens
├── AnLLM/                   # AnLLM baseline used in LightThinker evaluation
├── general_reasoning/       # LightThinker++ for math / general reasoning tasks
│   ├── synthetic/           # synthetic data generation pipeline
│   ├── infer/               # vLLM / HF inference with interactive memory tools
│   └── scripts/             # synthetic / train / infer / eval wrappers
├── agentic_reasoning/       # LightThinker++ for agentic / deep-research tasks
│   └── synthetic/           # synthetic + inference pipeline with search/visit tools
├── configs/                 # training configs for LightThinker and AnLLM
├── data/                    # training/eval data (unzip data.zip)
├── evaluation/              # evaluation utilities (eval_file.py, init.py)
├── train.sh / inference.sh             # LightThinker train/infer entry scripts
└── train_anllm.sh / inference_anllm.sh # AnLLM train/infer entry scripts
```

If you only care about one method, jump straight to its section:

| Method | Folder | Section |
|--------|--------|---------|
| LightThinker (implicit compression) | [`LightThinker/`](./LightThinker/) | [LightThinker](#lightthinker) |
| LightThinker++ (general reasoning) | [`general_reasoning/`](./general_reasoning/) | [LightThinker++ — General Reasoning](#lightthinker--general-reasoning) |
| LightThinker++ (agentic / deep research) | [`agentic_reasoning/`](./agentic_reasoning/) | [LightThinker++ — Agentic Reasoning](#lightthinker--agentic-reasoning) |

## 💡LightThinker

### 🔧Installation

```bash
git clone https://github.com/zjunlp/LightThinker
cd LightThinker
conda create -n lightthinker python=3.9 -y
conda activate lightthinker
pip install -r requirements.txt
cd data && unzip data.zip && cd ..
```


### 🏃Quick Start

> First, we train the model to learn how to compress (step 1). Then, we perform inference on the test set to obtain output results (step 2). Finally, we evaluate the output results (step 3).

#### Step 1. Training

To execute the training, run the following command:

```bash
bash train.sh
```

Currently, the script's parameters are set to run on a machine with 4 A800 GPUs. If you encounter OOM (Out Of Memory) issues, please reduce the `micro_batch_size` and `max_length`. For other parameters in the script, please refer to the [documentation](./ARGS.md).

#### Step 2. Inference

<details>
<summary><b>Inference with a downloaded model</b></summary>

If you are downloading a trained model from Huggingface, please set the `model_path` parameter in `inference.sh` to the absolute path of the model. The values of other parameters `ckpt` and `model_tag` will be ignored.
</details>

To execute the inference, run the following command:

```bash
bash inference.sh
```

Here, you need to modify the script file's `model_tag`, `model_short_tag`, `ckpt`, `output_tag`, and `split_size`. For details regarding the script's parameters, please refer to the [documentation](./ARGS.md).


#### Step 3. Evaluation

> [!NOTE]
> If this is your **first time** conducting an evaluation, please execute the following code first:
> ```bash
> python evaluation/init.py
> ```

To execute the evaluation, run the following command:

```bash
method=""
tokenizer_path=""
comp_config=""
model_type=""
dataset=""
bos_token=""
eos_token=""
cache_size=1024
file1=""
file2=""
file3=""
file4=""
python evaluation/eval_file.py \
  --method $method \
  --tokenizer_path $tokenizer_path \
  --comp_config $comp_config \
  --model_type $model_type \
  --dataset $dataset \
  --files $file1 $file2 $file3 $file4 \
  --cache_size $cache_size \
  --bos_token $bos_token \
  --eos_token $eos_token \
  --interaction
```

Please note that if you set `split_size>1` in the second step, the number of file i here should match the value of `split_size`. It should be noted that manual evaluation was conducted during the assessment. Use the `--interaction` flag to enable manual evaluation. The `cache_size` parameter is used for `H2O` and `SepLLM`, but not for `LightThinker` or `AnLLM`.

<details>
<summary><b>Evaluation Script Example</b></summary>

```bash
# The optional values for the method argument are 'anchor-token', 'normal', 'kvcache', and 'anchor-thought'.
method="anchor-thought"
tokenizer_path="Qwen/Qwen2.5-7B-Instruct"
comp_config="configs/LightThinker/qwen/v1.json"
model_type="qwen"
dataset="gpqa"
bos_token="<|im_start|>"
eos_token="<|im_end|>"
cache_size=1024
folder=""
ckpt=1045
file1="inference_results/${folder}/${dataset}/${ckpt}/1-4qwen_7b.jsonl"
file2="inference_results/${folder}/${dataset}/${ckpt}/2-4qwen_7b.jsonl"
file3="inference_results/${folder}/${dataset}/${ckpt}/3-4qwen_7b.jsonl"
file4="inference_results/${folder}/${dataset}/${ckpt}/4-4qwen_7b.jsonl"
python evaluation/eval_file.py \
  --method $method \
  --tokenizer_path $tokenizer_path \
  --comp_config $comp_config \
  --model_type $model_type \
  --dataset $dataset \
  --files $file1 $file2 $file3 $file4 \
  --cache_size $cache_size \
  --bos_token $bos_token \
  --eos_token $eos_token \
  --interaction
```
</details>

<details>
<summary><b>Manual Evaluation Instructions</b></summary>

When string matching fails, the output will be displayed in the format "Model Answer" <=> "Standard Answer". At this point, you can input "y" or "n" to evaluate this case. If you believe the model's answer extraction is incorrect, you can input "e" to print the model's complete output, and then input "y" or "n" to evaluate this case.
</details>

## 🚀LightThinker++ — General Reasoning

The `general_reasoning/` folder contains the **LightThinker++** pipeline for math / general reasoning benchmarks (GSM8K, MMLU, GPQA, BBH). The model is trained to call four memory primitives — `commit`, `expand`, `fold`, and `final_answer` — to actively manage its own scratchpad while reasoning.

### Installation

Requirements: Python 3.12, CUDA 12.x, PyTorch 2.7.

```bash
conda env create -f general_reasoning/environment.yml
conda activate lt
# flash-attn is not in environment.yml — install the wheel matching your stack:
pip install flash_attn-2.8.3+cu12torch2.7cxx11abiTRUE-cp312-cp312-linux_x86_64.whl
```

### Step 1. Synthetic Data Generation

Set credentials in a top-level `.env` (auto-loaded by the script):

| Variable | Description |
|----------|-------------|
| `GR_SYN_MODEL_NAME` | Model name served by the API endpoint |
| `GR_SYN_BASE_URL` | OpenAI-compatible API base URL |
| `GR_SYN_API_KEY` | API key |

Then run from the repo root:

```bash
bash general_reasoning/scripts/synthetic.sh
```

The script shards the dataset across `NUM_PROCESSES` parallel workers and calls `synthetic/main.py` on each shard. Output lands at `$OUTPUT_ROOT/proc_<i>/`.

### Step 2. SFT Data Construction

Convert raw synthetic trajectories into LLaMA-Factory / ms-swift compatible training data:

```bash
python general_reasoning/synthetic/data_curation/train_data_construct.py \
  --input  <path/to/raw_results.jsonl_or_dir> \
  --output general_reasoning/synthetic/curated_data/ \
  --filtering \
  --mode both \
  --strict
```

### Step 3. Training (via `ms-swift`)

Edit `MODEL_PATH`, `TRAIN_DATA_PATH`, `SAVE_PATH` in `general_reasoning/scripts/train.sh`, then run from `ms-swift/`:

```bash
bash general_reasoning/scripts/train.sh
```

Default learning rate guidance:
- `1e-5` — vanilla CoT (`--inference_type vanilla_cot`)
- `2e-5` — LightThinker++ interactive mode

### Step 4. Inference

```bash
# Vanilla CoT (default)
MODEL=/path/to/model bash general_reasoning/scripts/infer.sh <GPU_ID> gsm8k

# Multiple datasets (comma-separated)
MODEL=/path/to/model bash general_reasoning/scripts/infer.sh 0 --datasets gsm8k,mmlu,gpqa,bbh

# Interactive memory mode (LightThinker++)
INFER_MODE=interactive MODEL=/path/to/model bash general_reasoning/scripts/infer.sh 0 gsm8k

# Interactive + token budget mode (TokenSkip-style)
INFER_MODE=interactive TOKENS_MODE=budget MODEL=/path/to/model bash general_reasoning/scripts/infer.sh 0 gsm8k
```

Inference types: `vanilla_cot`, `interactive`, `token_skip`.

### Step 5. Evaluation

Aggregate inference results and compute accuracy, peak tokens, dependency, and throughput:

```bash
python general_reasoning/scripts/eval.py \
  --input_dir  path/to/results/ \
  --datasets   gsm8k,mmlu,gpqa,bbh \
  --dependency_mode ltthinker
```

See [`general_reasoning/README.md`](./general_reasoning/README.md) for the full argument reference and metric definitions.

## 🌐LightThinker++ — Agentic Reasoning

The `agentic_reasoning/` folder targets long-horizon deep-research / multi-hop QA tasks (BrowseComp-en, BrowseComp-zh, HotpotQA-MuSiQue, GAIA, xBench). The agent combines real web tools (`search`, `visit`) with the same `expand` / `fold` / `commit` memory primitives.

### Installation

```bash
bash agentic_reasoning/synthetic/setup.sh
```

### API Keys

Two external services are required for web search and page reading:

| Service | Purpose | Env var |
|---------|---------|---------|
| [Serper](https://serper.dev/) | Web search & Google Scholar | `SERPER_KEY_ID` |
| [Jina AI](https://jina.ai/) | Webpage content parsing | `JINA_API_KEYS` |

Plus the reasoning model:

| Variable | Description |
|----------|-------------|
| `REASONING_SK` | API key for the main reasoning model |
| `REASONING_ENDPOINT` | OpenAI-compatible base URL |
| `MODEL_NAME` | Model name served by the endpoint |

Two `.env` templates are provided — pick the one for your run:

```bash
cp agentic_reasoning/synthetic/.env.synthetic agentic_reasoning/synthetic/.env  # data generation
# or
cp agentic_reasoning/synthetic/.env.infer     agentic_reasoning/synthetic/.env  # inference
```

### Synthetic Data Generation

```bash
cd agentic_reasoning/synthetic
bash scripts/synthetic.sh
```

Override defaults inline:

```bash
bash scripts/synthetic.sh \
    --ports 8210 \
    --model_name your-model-name \
    --max_workers 10 \
    --iterations 3
```

Output is written to `results-synthetic/<EXPERIMENT_NAME>/iter<N>_raw_outputs.jsonl`.

### Inference

```bash
cd agentic_reasoning/synthetic
bash scripts/inference.sh
```

### Data Post-Processing

Convert raw trajectories into SFT training data:

```bash
python agentic_reasoning/synthetic/process/data_filter.py \
    --input  results-synthetic/my-run/iter1_raw_outputs.jsonl \
    --output curated/train_data.json
```

The same `ms-swift` training script from `general_reasoning/` can then be used for SFT.

See [`agentic_reasoning/synthetic/README.md`](./agentic_reasoning/synthetic/README.md) for the complete walkthrough including supported datasets, judge prompts, and filter criteria.

## 🎁Acknowledgement

Our training dataset is derived from [Bespoke-Stratos-17k](https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k). We utilized the baseline code for H2O from the [Meta-llama](https://github.com/meta-llama/llama-cookbook) repository, the baseline code for SepLLM from the [HKUDS](https://github.com/HKUDS/SepLLM) repository, the [`ms-swift`](https://github.com/modelscope/ms-swift) framework for full-parameter SFT of the LightThinker++ models, and the [TokenSkip](https://github.com/carriex/TokenSkip) work which inspired the `token_skip` inference mode in `general_reasoning/`. We extend our gratitude to the contributors for their outstanding work!


## 🚩Citation

If this work is helpful, please kindly cite as:

```bibtex
@article{DBLP:journals/corr/abs-2502-15589,
  author       = {Jintian Zhang and
                  Yuqi Zhu and
                  Mengshu Sun and
                  Yujie Luo and
                  Shuofei Qiao and
                  Lun Du and
                  Da Zheng and
                  Huajun Chen and
                  Ningyu Zhang},
  title        = {LightThinker: Thinking Step-by-Step Compression},
  journal      = {CoRR},
  volume       = {abs/2502.15589},
  year         = {2025},
  url          = {https://doi.org/10.48550/arXiv.2502.15589},
  doi          = {10.48550/ARXIV.2502.15589},
  eprinttype    = {arXiv},
  eprint       = {2502.15589},
  timestamp    = {Thu, 20 Mar 2025 13:28:42 +0100},
  biburl       = {https://dblp.org/rec/journals/corr/abs-2502-15589.bib},
  bibsource    = {dblp computer science bibliography, https://dblp.org}
}
```
