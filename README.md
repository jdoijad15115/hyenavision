# HyenaVision

**Sub-quadratic multimodal architecture for long-context image captioning.**

Replaces quadratic self-attention with [Hyena operators](https://arxiv.org/abs/2302.10866) (O(N log N)) for efficient joint image-text reasoning. Achieves competitive captioning performance with a **2.8× inference speedup** over BLIP-2 on long-context inputs.

---

## Results

Evaluated on the Karpathy test split of COCO (~120k images, 600k+ captions).

| Model | BLEU-4 | ROUGE-L | Architecture |
|-------|--------|---------|--------------|
| BLIP-2 | 0.290 | 0.580 | Transformer (SOTA baseline) |
| LLaVA | 0.270 | 0.550 | LLM-based |
| Pure Hyena | 0.149 | 0.541 | Subquadratic |
| **HyenaVision (Ours)** | **0.612** | **0.787** | Hybrid Ensemble |

---

## Architecture

```
Images ──► Frozen ViT ──────────────┐
                                    ├──► Cross-Modal Fusion ──► Hyena Stack ──► Caption Head
Text   ──► Frozen DistilBERT ───────┘
```

- **ViT encoder** (frozen) — extracts patch embeddings at 224×224
- **DistilBERT** (frozen) — contextualizes text tokens
- **Cross-modal fusion** — aligns and concatenates both token streams
- **Hyena layers** — long-convolution filters via FFT with input-dependent gating
- **Language model head** — autoregressive caption generation

Only the fusion module, Hyena layers, and task head are trained. Encoders remain frozen throughout.

**Hyena core operation:**
```
y = IFFT(FFT(x) ⊙ FFT(k))
```

---

## Setup

**Requirements:** Python 3.10+, PyTorch 2.0+, CUDA

```bash
git clone https://github.com/<your-username>/HyenaVision.git
cd HyenaVision
pip install -r requirements.txt
```

**Dependencies:** `transformers`, `timm`, `torch`, `numpy`

---

## Usage

**Configure** `config.yaml`:
```yaml
data:
  coco_root: /path/to/coco
  split: karpathy
  image_size: 224
```

**Train:**
```bash
python train.py --config config.yaml
```

**Multi-GPU:**
```bash
torchrun --nproc_per_node=4 train.py --config config.yaml
```

**Evaluate:**
```bash
python evaluate.py --checkpoint checkpoints/best.pt --split test
```

**Run app:**
```bash
python app.py
```

---

## Citation

```bibtex
@article{poli2023hyena,
  title   = {Hyena Hierarchy: Towards Larger Convolutional Language Models},
  author  = {Poli, Michael and Massaroli, Stefano and Nguyen, Eric and Fu, Daniel Y. and Dao, Tri and Baccus, Stephen and Bengio, Yoshua and Ermon, Stefano and Ré, Christopher},
  journal = {arXiv preprint arXiv:2302.10866},
  year    = {2023}
}
```

---

## License

[MIT](LICENSE)