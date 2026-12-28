---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Integração contínua"
modulo: "Questionário"
aula: 1
titulo: "Questionário"
duracao: ""
status: material
conteudo_id: 9306
video_id: ""
temas: []
---

# Questionário

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Integração contínua](../f304-integracao-continua.md) › [Questionário](f304-m06-questionario.md)

← [Trocando de Quality Gate](../m05-sonarqube/f304-m05-a08-trocando-de-quality-gate.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. O que é a Integração Contínua (ou Continuous Integration)?**

- É o ato de realização de merge do branch develop para o main, com revisão de outros desenvolvedores.
- O CI apenas realiza teste unitários para manter uma base de códigos livre de erros.
- É uma extensão do VS Code que automatiza os testes da base de códigos.
- É o processo de integrar modificações na base de códigos de forma contínua e automatizada, para mais velocidade e segurança no desenvolvimento de software.

**2. São alguns dos processos realizados no CI:**

- Criação de features, correção de bugs, execução de testes e refatoração.
- Execução de testes, linter, verificação de código e qualidade, geração de tags e releases.
- Execução de testes, linter, criação de features e refatoração.
- Nenhuma das opções deste enunciado.

**3. Não é possível executar o GitHub Actions usando diferentes versões de uma linguagens de programação ao mesmo tempos.**

- Falso
- Verdadeiro

**4. O caminho usado para criar um workflow do GitHub Actions é:**

- .github/workflows/`<arquivo_com_qualquer_nome>`.yaml
- .git/github/workflows.yaml
- .github/workflows.toml
- .github/workflows/`<arquivo_com_qualquer_nome>`.toml

**5. Qual a importância de usar o jobs -> check-application -> steps -> uses: actions/checkout@v2?**

- Baixar o repositório na máquina com o SO que foi previamente setado.
- Executar o 'git checkout main' para garantir que a branch correta está sendo usada.
- Criar as variáveis de ambiente dentro da máquina criada.
- Remover a máquina criada para finalizar o processo de CI.

**6. Criar regras de proteção das branches main/master e develop é essencial para o processo de CI.**

- Verdadeiro.
- Falso.

**7. Para que serve o 'Require status checks to pass before merging' nos settings do repositório no GitHub?**

- Permitir o merge com pelos menos um processo de CI aprovado.
- Permitir o merge apenas com o code review aprovado.
- Nenhuma das opções deste enunciado.
- Garantir que o merge da branch só seja possível depois que o processo de CI selecionado passe com êxito.

**8. No SonarQube, para que a criação de rules é necessária?**

- Para gerar uma melhor integração com o GitHub.
- Para estabelecer uma sequência correta de execução no GitHub Actions.
- Para autorizar o merge com o branch main.
- Nenhuma das opções deste enunciado.

**9. No SonarQube, o Quality Gate tem como objetivo:**

- Nenhuma das opções deste enunciado.
- Estabelecer os critérios mínimos para que a base de código seja aprovada nos testes do SonarQube.
- Garantir que todo o código não tem erros de lógica de programação.
- Rodar o teste de lint no código testado.

**10. É possível criar uma imagem Docker e fazer um push depois de um processo bem sucedido de CI no GitHub Actions.**

- Verdadeiro.
- Falso.

---

← [Trocando de Quality Gate](../m05-sonarqube/f304-m05-a08-trocando-de-quality-gate.md)
