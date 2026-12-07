# Resultados gerados por analise/analise.py

## Amostra e qualidade

- Participantes completos no CSV: 17; passaram na checagem de atenção: 17.
- Tempo de resposta (min): mediana 16.8, média 15.2, mínimo 5.5, máximo 27.8.
- Respostas rápidas (< 50% da mediana, 8.4 min): 14, 16, 17, 20, 23, 26.
- Linha reta no bloco 3: 16, 20, 24; no 4.2: 16, 18, 21, 23.
- Marcaram "Não faço essa tarefa" alguma vez: 0.
- Ninguém foi excluído além da checagem; rápidos e linha reta só são sinalizados. A análise de sensibilidade refaz os testes sem 16.

## Índices

- Delegação (média do bloco 3): mediana 3.30; alfa de Cronbach 0.79.
- Autonomia (média do 4.2a–d): mediana 3.75; alfa de Cronbach 0.72.
- Autoeficácia (contagem do 4.5, 0–4): mediana 3.
- Com n pequeno, o alfa é instável; relatar como indicativo.

## H2: delegação por tarefa

- Ordem (mais para menos delegada): 3.6 Depurar e corrigir erros (3.59); 3.4 Escrever código novo (3.59); 3.9 Escrever documentação (3.59); 3.3 Entender código existente (3.53); 3.5 Modificar ou refatorar código (3.53); 3.7 Escrever testes e verificar (3.47); 3.2 Planejar a solução ou arquitetura (3.12); 3.1 Entender o problema ou requisitos (3.06); 3.8 Configurar ambiente e executar comandos (3.06); 3.10 Aprender conceito ou tecnologia nova (2.88)
- Friedman: chi² = 20.67, gl = 9, p = 0.0142, W de Kendall = 0.14 (n = 17).
- Testes e configuração (média de 3.7 e 3.8, mediana 3.5) vs. planejamento (3.2, mediana 3.0): Wilcoxon W = 7.5, p = 0.2623.

## Correlações de Spearman

| hipótese   | x                                         | y                                   |   n |    rho |   ic95_inf |   ic95_sup |     p |   p_holm |
|:-----------|:------------------------------------------|:------------------------------------|----:|-------:|-----------:|-----------:|------:|---------:|
| H1         | 1.4 Frequência de uso                     | Delegação (bloco 3)                 |  17 |  0.184 |     -0.318 |      0.631 | 0.49  |        1 |
| H1         | 7.4 Tempo de uso de IA                    | Delegação (bloco 3)                 |  17 |  0.17  |     -0.37  |      0.623 | 0.519 |        1 |
| H3         | 6.2 Confio na ferramenta                  | Delegação (bloco 3)                 |  17 |  0.105 |     -0.381 |      0.533 | 0.684 |        1 |
| H3         | 6.1 Acredito mesmo sem ter certeza        | Delegação (bloco 3)                 |  17 | -0.014 |     -0.529 |      0.551 | 0.957 |        1 |
| H3         | 6.2 Confio na ferramenta                  | 2.1 Jeito mais comum de trabalhar   |  17 |  0.28  |     -0.341 |      0.748 | 0.38  |        1 |
| H4         | Autonomia (4.2)                           | Delegação (bloco 3)                 |  17 | -0.038 |     -0.504 |      0.422 | 0.879 |        1 |
| H4         | 4.1 Confiança para programar sem IA       | Delegação (bloco 3)                 |  17 | -0.036 |     -0.532 |      0.458 | 0.885 |        1 |
| H4         | Autoeficácia (4.5)                        | Delegação (bloco 3)                 |  17 |  0.249 |     -0.311 |      0.77  | 0.329 |        1 |
| H4         | 4.1 Confiança para programar sem IA       | 2.1 Jeito mais comum de trabalhar   |  17 | -0.048 |     -0.623 |      0.481 | 0.858 |        1 |
| H4         | 2.3 Pede à IA antes de tentar entender    | 4.1 Confiança para programar sem IA |  17 |  0.11  |     -0.42  |      0.582 | 0.724 |        1 |
| H5         | 7.3 Nível autoavaliado                    | 6.1 Acredito mesmo sem ter certeza  |  17 |  0.004 |     -0.533 |      0.6   | 0.98  |        1 |
| H5         | 7.3 Nível autoavaliado                    | 6.2 Confio na ferramenta            |  17 |  0.268 |     -0.269 |      0.693 | 0.322 |        1 |
| H5         | 7.1 Anos programando                      | 6.1 Acredito mesmo sem ter certeza  |  17 |  0.299 |     -0.304 |      0.789 | 0.24  |        1 |
| H5         | 7.1 Anos programando                      | 6.2 Confio na ferramenta            |  17 |  0.114 |     -0.414 |      0.558 | 0.768 |        1 |
| Extra      | Delegação (bloco 3)                       | 5.2 Capacidade de programar sem IA  |  17 | -0.031 |     -0.478 |      0.475 | 0.89  |        1 |
| Extra      | 6.3 Confiança para avaliar o código da IA | 6.1 Acredito mesmo sem ter certeza  |  17 | -0.056 |     -0.539 |      0.514 | 0.827 |        1 |
| Extra      | 4.3 Travado ou frustrado sem a IA         | Delegação (bloco 3)                 |  17 | -0.034 |     -0.598 |      0.542 | 0.911 |        1 |

- Atenção: 1.4 só tem 2 valores distintos; H1 fica pouco testável.

## Autonomia × delegação por nível

| grupo                      |   n |    rho |   ic95_inf |   ic95_sup |     p |
|:---------------------------|----:|-------:|-----------:|-----------:|------:|
| Todos                      |  17 | -0.038 |     -0.503 |      0.428 | 0.875 |
| Avançado ou especialista   |   7 | -0.808 |     -1     |     -0.348 | 0.051 |
| Iniciante ou intermediário |  10 | -0.5   |     -0.945 |      0.313 | 0.144 |

## Nível autoavaliado (Mann-Whitney)

| variável                                  |   n1 |   n2 |   mediana1 |   mediana2 |    U |     p |   r_bisserial |   p_holm |
|:------------------------------------------|-----:|-----:|-----------:|-----------:|-----:|------:|--------------:|---------:|
| Delegação (bloco 3)                       |   10 |    7 |        3.1 |        3.9 | 10   | 0.016 |        -0.714 |    0.098 |
| Autonomia (4.2)                           |   10 |    7 |        3.5 |        4   | 13   | 0.033 |        -0.629 |    0.163 |
| 4.1 Confiança para programar sem IA       |   10 |    7 |        2.5 |        3   | 25   | 0.329 |        -0.286 |    1     |
| 6.1 Acredito mesmo sem ter certeza        |   10 |    7 |        3   |        3   | 34.5 | 1     |        -0.014 |    1     |
| 6.2 Confio na ferramenta                  |   10 |    7 |        4   |        4   | 29.5 | 0.541 |        -0.157 |    1     |
| 6.3 Confiança para avaliar o código da IA |   10 |    7 |        3   |        5   |  4.5 | 0.002 |        -0.871 |    0.014 |
| 5.2 Capacidade de programar sem IA        |   10 |    7 |        2   |        2   | 39.5 | 0.664 |         0.129 |    1     |

## Corte de dois anos de experiência (Mann-Whitney, complementar)

- Classificados no mesmo grupo pelos dois critérios: 15 de 17.

| grupo_experiencia                           |   Avançado ou especialista |   Iniciante ou intermediário |
|:--------------------------------------------|---------------------------:|-----------------------------:|
| Experiente (2 anos ou mais)                 |                          7 |                            2 |
| Iniciante (menos de 2 anos ou não trabalha) |                          0 |                            8 |

| variável                                  |   n1 |   n2 |   mediana1 |   mediana2 |    U |     p |   r_bisserial |   p_holm |
|:------------------------------------------|-----:|-----:|-----------:|-----------:|-----:|------:|--------------:|---------:|
| Delegação (bloco 3)                       |    8 |    9 |       2.95 |        3.7 |  9   | 0.01  |        -0.75  |    0.068 |
| Autonomia (4.2)                           |    8 |    9 |       3.5  |        4   | 20.5 | 0.142 |        -0.431 |    0.708 |
| 4.1 Confiança para programar sem IA       |    8 |    9 |       2.5  |        3   | 24   | 0.244 |        -0.333 |    0.976 |
| 6.1 Acredito mesmo sem ter certeza        |    8 |    9 |       3    |        3   | 30   | 0.58  |        -0.167 |    1     |
| 6.2 Confio na ferramenta                  |    8 |    9 |       4    |        4   | 33.5 | 0.809 |        -0.069 |    1     |
| 6.3 Confiança para avaliar o código da IA |    8 |    9 |       3    |        5   | 10   | 0.01  |        -0.722 |    0.068 |
| 5.2 Capacidade de programar sem IA        |    8 |    9 |       2    |        2   | 42.5 | 0.521 |         0.181 |    1     |

## Estudantes vs. quem trabalha (só descritivo)

|                                           |   Só estuda (n = 3), mediana |   Trabalha (n = 14), mediana |
|:------------------------------------------|-----------------------------:|-----------------------------:|
| Delegação (bloco 3)                       |                          3   |                          3.4 |
| Autonomia (4.2)                           |                          3.5 |                          4   |
| 4.1 Confiança para programar sem IA       |                          2   |                          3   |
| 6.1 Acredito mesmo sem ter certeza        |                          3   |                          3   |
| 6.2 Confio na ferramenta                  |                          4   |                          4   |
| 6.3 Confiança para avaliar o código da IA |                          2   |                          3.5 |
| 5.2 Capacidade de programar sem IA        |                          3   |                          2   |

## Sensibilidade (sem o participante 16)

- Retirado: 16 (resposta rápida e linha reta no bloco 3 e no 4.2); n = 16.
- Friedman (H2): chi² = 20.67, p = 0.0142, W de Kendall = 0.14 (n = 16).
- Resultados que mudam de lado do limiar p_holm < 0,05: nenhum.

| hipótese   | x                                         | y                                   |    rho |   p_holm |   rho_sem |   p_holm_sem |
|:-----------|:------------------------------------------|:------------------------------------|-------:|---------:|----------:|-------------:|
| H1         | 1.4 Frequência de uso                     | Delegação (bloco 3)                 |  0.184 |        1 |     0.11  |            1 |
| H1         | 7.4 Tempo de uso de IA                    | Delegação (bloco 3)                 |  0.17  |        1 |     0.178 |            1 |
| H3         | 6.2 Confio na ferramenta                  | Delegação (bloco 3)                 |  0.105 |        1 |     0.144 |            1 |
| H3         | 6.1 Acredito mesmo sem ter certeza        | Delegação (bloco 3)                 | -0.014 |        1 |     0.104 |            1 |
| H3         | 6.2 Confio na ferramenta                  | 2.1 Jeito mais comum de trabalhar   |  0.28  |        1 |     0.292 |            1 |
| H4         | Autonomia (4.2)                           | Delegação (bloco 3)                 | -0.038 |        1 |    -0.106 |            1 |
| H4         | 4.1 Confiança para programar sem IA       | Delegação (bloco 3)                 | -0.036 |        1 |    -0.187 |            1 |
| H4         | Autoeficácia (4.5)                        | Delegação (bloco 3)                 |  0.249 |        1 |     0.245 |            1 |
| H4         | 4.1 Confiança para programar sem IA       | 2.1 Jeito mais comum de trabalhar   | -0.048 |        1 |    -0.117 |            1 |
| H4         | 2.3 Pede à IA antes de tentar entender    | 4.1 Confiança para programar sem IA |  0.11  |        1 |     0.167 |            1 |
| H5         | 7.3 Nível autoavaliado                    | 6.1 Acredito mesmo sem ter certeza  |  0.004 |        1 |     0.106 |            1 |
| H5         | 7.3 Nível autoavaliado                    | 6.2 Confio na ferramenta            |  0.268 |        1 |     0.313 |            1 |
| H5         | 7.1 Anos programando                      | 6.1 Acredito mesmo sem ter certeza  |  0.299 |        1 |     0.339 |            1 |
| H5         | 7.1 Anos programando                      | 6.2 Confio na ferramenta            |  0.114 |        1 |     0.111 |            1 |
| Extra      | Delegação (bloco 3)                       | 5.2 Capacidade de programar sem IA  | -0.031 |        1 |     0.028 |            1 |
| Extra      | 6.3 Confiança para avaliar o código da IA | 6.1 Acredito mesmo sem ter certeza  | -0.056 |        1 |     0.066 |            1 |
| Extra      | 4.3 Travado ou frustrado sem a IA         | Delegação (bloco 3)                 | -0.034 |        1 |     0.016 |            1 |

| variável                                  |   r_bisserial |     p |   p_holm |   r_bisserial_sem |   p_sem |   p_holm_sem |
|:------------------------------------------|--------------:|------:|---------:|------------------:|--------:|-------------:|
| Delegação (bloco 3)                       |        -0.714 | 0.016 |    0.098 |            -0.667 |   0.034 |        0.203 |
| Autonomia (4.2)                           |        -0.629 | 0.033 |    0.163 |            -0.6   |   0.054 |        0.271 |
| 4.1 Confiança para programar sem IA       |        -0.286 | 0.329 |    1     |            -0.183 |   0.565 |        1     |
| 6.1 Acredito mesmo sem ter certeza        |        -0.014 | 1     |    1     |            -0.133 |   0.689 |        1     |
| 6.2 Confio na ferramenta                  |        -0.157 | 0.541 |    1     |            -0.2   |   0.463 |        1     |
| 6.3 Confiança para avaliar o código da IA |        -0.871 | 0.002 |    0.014 |            -0.85  |   0.004 |        0.029 |
| 5.2 Capacidade de programar sem IA        |         0.129 | 0.664 |    1     |             0.1   |   0.765 |        1     |
