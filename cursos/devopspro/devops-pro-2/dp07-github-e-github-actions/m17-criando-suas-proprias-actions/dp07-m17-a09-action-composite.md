---
tipo: material
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Criando suas próprias Actions"
aula: 9
titulo: "Action Composite"
duracao: ""
status: material
conteudo_id: 968
video_id: ""
temas: []
---

# Action Composite

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Criando suas próprias Actions](dp07-m17-criando-suas-proprias-actions.md)

← [Action Composite](../m17-criando-suas-proprias-actions/dp07-m17-a08-action-composite.md) · [Utilizando a Action Composite em um Workflow](../m17-criando-suas-proprias-actions/dp07-m17-a10-utilizando-a-action-composite-em-um-workflow.md) →

## Conteúdo

Arquivo Action.yml

```yaml
name: 'Workflow Evento'
author: 'Fabricio Veronez'
description: 'Adiciona um comentário a um issue ou pull request'
inputs:
  GITHUB_TOKEN:
    description: 'Token do GitHub'
    required: true
  issue-id:
    description: 'ID do issue ou pull request'
    required: true
  comment:
    description: 'Comentário a ser adicionado'
    required: true
outputs:
  comment-id:
    description: 'ID do comentário criado'
    value: ${{ steps.comment-action.outputs.comment-id }}
runs:
  using: "composite"
  steps:
    - name: Adicionando comentário
      shell: bash
      id: comment-action
      env:
        GITHUB_TOKEN: ${{ inputs.GITHUB_TOKEN }}
        ISSUE_ID: ${{ inputs.issue-id }}
        COMMENT: ${{ inputs.comment }}
      run: |
        GITHUB_TOKEN=$GITHUB_TOKEN
        ISSUE_ID=$ISSUE_ID
        COMMENT=$COMMENT

        # Inicialize o cliente do GitHub
        response=$(curl -s -X POST -H "Authorization: token ${GITHUB_TOKEN}" \
            -H "Accept: application/vnd.github.v3+json" \
            https://api.github.com/repos/${GITHUB_REPOSITORY}/issues/${ISSUE_ID}/comments \
            -d "{\"body\": \"${COMMENT}\"}")

        # Obtenha o ID do comentário criado
        comment_id=$(echo $response | jq -r .id)

        echo

        # Define o output com o ID do comentário

        echo "comment-id=$(echo $comment_id)" >> $GITHUB_OUTPUT

        echo "Comentário adicionado com sucesso! ID do comentário: $comment_id"
```

Arquivo Action.yml

---

← [Action Composite](../m17-criando-suas-proprias-actions/dp07-m17-a08-action-composite.md) · [Utilizando a Action Composite em um Workflow](../m17-criando-suas-proprias-actions/dp07-m17-a10-utilizando-a-action-composite-em-um-workflow.md) →
