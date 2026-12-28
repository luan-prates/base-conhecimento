---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Coder Toolbox - Conceitos essenciais para programar com IA"
modulo: "Módulo 1 - Preparando sua máquina para programar com IA"
aula: 9
titulo: "Quiz 1 — Ambiente, Bibliotecas, Erros e Versionamento com Git"
duracao: ""
status: material
conteudo_id: 97202
video_id: ""
temas: []
---

# Quiz 1 — Ambiente, Bibliotecas, Erros e Versionamento com Git

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Coder Toolbox - Conceitos essenciais para programar com IA](../as14-coder-toolbox-conceitos-essenciais-para.md) › [Módulo 1 - Preparando sua máquina para programar com IA](as14-m01-modulo-1-preparando-sua-maquina-para.md)

← [Guia de Instalação – Git](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a08-guia-de-instalacao-git.md) · [APIs (conectando nosso app com o mundo)](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a10-apis-conectando-nosso-app-com-o-mundo.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Ao executar um script, o Python exibe um stack trace com várias linhas, terminando com a mensagem "ModuleNotFoundError: No module named 'pandas'". Considerando a forma recomendada de ler um stack trace, qual é a interpretação correta dessa situação?**

- O erro está necessariamente na primeira linha do stack trace, e a última linha deve ser ignorada.
- A última linha do stack trace indica o que de fato aconteceu: a biblioteca Pandas não estava instalada naquele ambiente.
- O erro indica que o computador não tem memória suficiente para rodar o script.
- O código está com uma vírgula sobrando em algum lugar, que deve ser corrigida manualmente.

**2. Compare pip e uv como gerenciadores de pacotes Python. Qual alternativa descreve corretamente uma diferença entre eles, segundo o material?**

- O pip e o uv são exatamente a mesma ferramenta, apenas com nomes diferentes.
- O uv só funciona em sistemas Linux, enquanto o pip funciona em qualquer sistema operacional.
- O pip cria ambientes virtuais isolados automaticamente, enquanto o uv exige configuração manual para isso.
- O pip é o gerenciador de pacotes padrão do Python, enquanto o uv também permite criar ambientes virtuais isolados por projeto, sendo por isso a opção recomendada.

**3. Um script de controle de estoque rodava sem apresentar nenhum erro no terminal, mas produzia uma lista de reposição de produtos incorreta. Diante desse tipo de situação, qual é a abordagem mais indicada?**

- Reescrever o script inteiro do zero, sem tentar entender a causa do problema.
- Ignorar o problema, já que a ausência de erro no terminal indica que o script está correto.
- Descrever à IA o resultado esperado e o resultado obtido, pedindo para localizar o ponto exato onde os valores começam a divergir, antes de qualquer correção.
- Envolver todo o código em um bloco que ignora qualquer erro, para que ele pare de aparecer.

**4. Qual é a principal razão para usar o uv para criar um ambiente virtual isolado para cada projeto Python, em vez de instalar bibliotecas de forma global no computador?**

- Impedir que a IA tenha acesso ao projeto.
- Evitar que a atualização de uma biblioteca para um projeto novo quebre projetos antigos que dependem de versões diferentes.
- Aumentar a velocidade de execução dos scripts Python.
- Reduzir o tamanho dos arquivos de código Python.

**5. Considere as afirmações a seguir sobre o modelo mental do Git (mesa de trabalho, palco e álbum). I. A mesa de trabalho representa os arquivos como estão agora na pasta do projeto. II. O palco é o lugar onde ficam guardados para sempre todos os commits já feitos no projeto. III. Um arquivo pode ser retirado do palco sem perder o conteúdo que já tinha sido alterado. IV. O arquivo .gitignore serve para listar arquivos e pastas que não devem ser incluídos nos commits, como pastas de ambiente virtual e segredos. Assinale a alternativa que indica corretamente quais afirmações são verdadeiras.**

- Apenas I e II são verdadeiras.
- Apenas I, III e IV são verdadeiras.
- Todas são verdadeiras.
- Apenas II e III são verdadeiras.

---

← [Guia de Instalação – Git](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a08-guia-de-instalacao-git.md) · [APIs (conectando nosso app com o mundo)](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a10-apis-conectando-nosso-app-com-o-mundo.md) →
