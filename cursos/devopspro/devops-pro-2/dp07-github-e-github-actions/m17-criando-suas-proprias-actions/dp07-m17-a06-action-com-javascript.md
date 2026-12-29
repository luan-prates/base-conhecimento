---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Criando suas próprias Actions"
aula: 6
titulo: "Action com Javascript"
duracao: ""
status: material
conteudo_id: 965
video_id: ""
temas: []
---

# Action com Javascript

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Criando suas próprias Actions](dp07-m17-criando-suas-proprias-actions.md)

← [Action com Javascript](../m17-criando-suas-proprias-actions/dp07-m17-a05-action-com-javascript.md) · [Utilizando a Action Javascript em um Workflow](../m17-criando-suas-proprias-actions/dp07-m17-a07-utilizando-a-action-javascript-em-um-workflow.md) →

## Conteúdo

Action com Javascript

```text
const core = require('@actions/core');
const github = require('@actions/github');

async function run() {
  try {
    // Obtem os inputs da action
    const token = core.getInput('GITHUB_TOKEN');
    const issueId = core.getInput('issue-id');
    const comment = core.getInput('comment');

    // Inicializa o cliente do GitHub
    const octokit = github.getOctokit(token);

    // Obtem o contexto do repositório
    const context = github.context;
    const { owner, repo } = context.repo;

    // Adiciona um comentário ao issue ou pull request
    const response = await octokit.rest.issues.createComment({
      owner: owner,
      repo: repo,
      issue_number: issueId,
      body: comment,
    });

    // Obtenha o ID do comentário criado
    const commentId = response.data.id;

    // Define o output com o ID do comentário
    core.setOutput('comment-id', commentId);

    console.log('Comentário adicionado com sucesso! ID do comentário:', commentId);
  } catch (error) {
    core.setFailed(`Erro ao adicionar comentário: ${error.message}`);
  }
}

run();
```

---

← [Action com Javascript](../m17-criando-suas-proprias-actions/dp07-m17-a05-action-com-javascript.md) · [Utilizando a Action Javascript em um Workflow](../m17-criando-suas-proprias-actions/dp07-m17-a07-utilizando-a-action-javascript-em-um-workflow.md) →
