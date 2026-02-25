# 🤖 Automação de Cadastro de Treinos - TecnoFit (RPA)

Este projeto é um script de Automação Robótica de Processos (RPA) desenvolvido sob medida para automatizar o lançamento de planilhas de treinos de alunos na plataforma TecnoFit. 

O sistema lê dinamicamente os dados de planilhas Excel estruturadas e reproduz os movimentos humanos no navegador para cadastrar exercícios, séries, repetições, tempos e pesos de forma 100% autônoma.

## 🎯 O Grande Desafio: FlutterFlow e Telas Opacas
O desafio central deste projeto foi a arquitetura do site alvo. A plataforma foi desenvolvida em **FlutterFlow**, o que significa que a interface web é renderizada em *Canvas* (um DOM opaco). 

Para um robô tradicional de Web Scraping (como o Selenium puro), a página inteira aparece como uma grande "imagem em branco", sem elementos HTML (como `<button>` ou `<input>`) para inspecionar e interagir. 

### 🚧 A Barreira da Resolução de Tela
A solução inicial foi utilizar o **PyAutoGUI** em conjunto com **Visão Computacional (OpenCV/Pillow)** para que o robô lesse a tela e clicasse por reconhecimento de imagem e coordenadas de pixels. 

No entanto, surgiu um segundo grande obstáculo: **a diferença de resolução**. O ambiente de desenvolvimento (meu PC) possuía uma resolução e escala de tela diferentes do ambiente de produção (o notebook da cliente). Como o clique por coordenada (X, Y) é absoluto, o robô "errava" os botões na máquina da cliente.

### 💡 A Solução Implementada
Para contornar esse cenário complexo após dezenas de testes:
1. **Mapeamento de Pixels Customizado:** Foi feito um mapeamento minucioso de coordenadas (Pixel a Pixel) ajustado especificamente para a resolução e o aspecto do monitor da cliente.
2. **Navegação Híbrida:** Integração de atalhos de teclado inteligentes (para rolagem e seleção) combinados com os cliques em coordenadas exatas, garantindo que o robô sempre estivesse na área visível correta antes de agir.
3. **Lógica de Leitura de Planilhas:** Um motor em Pandas que interpreta abas de configuração e abas de treino, tratando dados vazios ou inconsistentes antes de enviá-los para a interface.

## 🛠️ Tecnologias Utilizadas

O projeto faz uso de um ecossistema robusto de bibliotecas Python:

* **Automação de Interface e Visão Computacional:**
  * `pyautogui`: Controle absoluto de mouse e teclado.
  * `opencv-python` e `pillow`: Base para manipulação e reconhecimento de imagens/pixels na tela.
* **Manipulação de Dados:**
  * `pandas` e `openpyxl`: Leitura, limpeza e iteração dos dados dos alunos via planilhas `.xlsx`.
* **Navegação Web e Estrutura base:**
  * `selenium` e `webdriver-manager`: Auxílio na abertura e controle do ambiente do navegador.
* **Interface Gráfica e Empacotamento:**
  * `customtkinter`: Para a criação de eventuais interfaces de usuário modernas.
  * `packaging`: Para gerenciamento de dependências e versões.

## ⚙️ Estrutura da Planilha (Input)
Para o robô funcionar corretamente, ele exige um modelo rígido de Excel:
* **Aba `CONFIG`:** Contém `ID`, `NOME DO ALUNO`, `Nome Planilha`, `Quantidade de Treino`.
* **Abas de Treinos (`Treino A`, `Treino B`, etc):** Contém `Ordem`, `Nome do Exercício`, `Séries`, `TIPO`, `Repetições`, `Peso`.

---
*Projeto desenvolvido como solução de automação freelancer para otimização de tempo de profissionais de Educação Física.*
