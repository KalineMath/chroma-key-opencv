# Projeto 01 — Chroma Key com OpenCV (e Robust Video Matting)

Primeiro projeto da minha Especialização em Visão Computacional (Sigmoidal), executado em 22/12/2026.
O objetivo: recortar uma pessoa de um vídeo e colocá-la sobre outro cenário, de duas formas — pela cor (chroma key clássico) e por um modelo treinado (Robust Video Matting), que dispensa o fundo verde.

![Resultado do chroma key: pessoa recortada sobre o cenário de praia](Resultado%20do%20chroma%20key%20para%20subir%20no%20GitHub.png)

*Resultado da técnica clássica. Repare no leve halo esverdeado nas bordas, principalmente nas mãos em movimento — é a limitação que a segunda técnica resolve melhor.*

## Técnica 1 — Chroma key por cor (OpenCV)

A ideia é a de um molde: onde o pixel é verde, entra o cenário novo; onde não é, fica a pessoa.

1. **Identificar a cor do fundo.** O fundo não é um verde só — a luz cria tons claros e escuros. Clicando em vários pontos do fundo, o programa registra a faixa de tons, do mais escuro ao mais claro. No meu teste, em BGR (a ordem de cores do OpenCV: azul, verde, vermelho):
   - `lower = [42, 114, 53]`
   - `upper = [55, 138, 85]`

   O número do meio (verde) bem mais alto que os outros dois é o que denuncia o fundo.
2. **Criar a máscara.** Para cada quadro do vídeo, os pixels dentro da faixa viram branco (entra o cenário) e os de fora viram preto (fica a pessoa).
3. **Compor.** O cenário de praia entra onde a máscara é branca; a pessoa permanece onde ela é preta, quadro a quadro.

### Como rodar

```bash
pip install opencv-python numpy

# 1) descobrir a faixa de cor do fundo (clique nos pontos verdes, Q para fechar)
python identificar_cor.py -i data/webcam.mp4

# 2) rodar o chroma key: -i é o vídeo da pessoa, -b é o cenário
python projeto_01.py -i data/webcam.mp4 -b data/praia.mp4
```

Ambiente do meu teste: Windows, Python 3.14.11, OpenCV 5.1.0, NumPy 2.5.5, VS Code.

### Limitação observada

Nas bordas da pessoa — sobretudo nas mãos em movimento — aparece um halo esverdeado: é o reflexo do fundo verde, cuja cor fica fora da faixa identificada. Alargar a faixa come parte da pessoa; estreitar deixa mais halo. Esse equilíbrio é o limite da técnica por cor.

## Técnica 2 — Robust Video Matting (sem fundo verde)

A segunda técnica usa o [Robust Video Matting](https://github.com/PeterL1n/RobustVideoMatting), um modelo treinado que reconhece a pessoa e a recorta de qualquer vídeo, sem parede verde. Rodei a demonstração oficial no Google Colab, com GPU T4, usando o vídeo demo do próprio projeto. O processamento terminou e baixei as três saídas geradas:

- `com.mp4` — a pessoa composta sobre fundo verde;
- `pha.mp4` — o canal alpha (o "molde", agora com bordas suaves);
- `fgr.mp4` — a pessoa recortada (foreground).

Detalhe de execução: o notebook oficial quebra com a versão atual da biblioteca `av` (`AttributeError: 'str' object has no attribute 'numerator'`); fixar `av==13.0.0` na célula de instalação resolve.

## O que aprendi

- Uma imagem/vídeo para o computador é uma grade de números, e o OpenCV lê cores em **BGR**, não RGB.
- Segmentação por cor é, no fundo, uma pergunta feita pixel a pixel: "este tom está dentro da faixa?"
- A máscara é o coração do processo: branco entra o cenário, preto fica a pessoa.
- Um modelo treinado troca a regra manual de cor por reconhecimento aprendido — e entrega bordas muito melhores, ao custo de precisar de GPU.

## Próximo passo

Repetir as duas técnicas com um vídeo meu, gravado no celular, e comparar os resultados.

## Créditos

Projeto da Especialização em Visão Computacional da Sigmoidal (Módulo 2 — Fundamentos do Processamento de Imagem). Os vídeos e o código-base são do material do curso; a execução, a identificação da faixa de cor e as observações acima são minhas. Robust Video Matting é de Peter Lin e colaboradores.

---

*EN summary: First computer-vision project — classic chroma key with OpenCV (color-range mask in BGR, lower [42, 114, 53], upper [55, 138, 85]) compositing a person over a beach scene, plus the Robust Video Matting demo on Colab (GPU) for background removal without a green screen. Main observation: green spill/halo on moving edges is the limit of color-based segmentation.*
