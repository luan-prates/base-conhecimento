---
tipo: material
curso: "Analista de Dados"
disciplina: "Git e GitHub - Controle de Versão e Colaboração"
modulo: "Trabalhando em equipe com GitHub e Pull Requests"
aula: 3
titulo: "Colaborando com Projetos Abertos: Entendendo o Fork"
duracao: ""
status: material
conteudo_id: 62605
video_id: ""
temas: []
---

# Colaborando com Projetos Abertos: Entendendo o Fork

[Analista de Dados](../../00-analista-de-dados.md) › [Git e GitHub - Controle de Versão e Colaboração](../da30-git-e-github-controle-de-versao-e-colaboracao.md) › [Trabalhando em equipe com GitHub e Pull Requests](da30-m06-trabalhando-em-equipe-com-github-e-pull.md)

← [Criando e Gerenciando Pull Requests no GitHub](../m06-trabalhando-em-equipe-com-github-e-pull/da30-m06-a02-criando-e-gerenciando-pull-requests-no-github.md) · [Como o GitHub pode ser um portfólio para seus projetos?](../m07-criando-e-personalizando-o-perfil-no/da30-m07-a01-como-o-github-pode-ser-um-portfolio-para-seus.md) →

Material: <https://drive.google.com/file/d/1mMlJf_zLFwrwcqHQBIe_2SZjKy4Sk8yC/view?usp=sharing>

## Conteúdo

#### 5.3 Colaborando com Projetos Abertos: Entendendo o Fork

Você já aprendeu como utilizar o **git clone** para pegar projetos abertos e trazê-los para o seu computador. Mas, quando o objetivo é colaborar com projetos de outras pessoas, usamos o **fork**. O fork cria uma cópia do repositório original na sua própria conta do GitHub, permitindo que você faça alterações e contribuições sem afetar diretamente o projeto original.

#### Qual a função do Fork?

O fork tem duas funções principais:

- **Criação de uma cópia independente:** Ao fazer um fork, você gera uma cópia do repositório original na sua conta. Essa cópia é totalmente independente, permitindo que você modifique, experimente e adicione novas funcionalidades sem interferir no projeto principal.
- **Facilitar a colaboração:** Após fazer as alterações desejadas em seu fork, você pode abrir um *Pull Request* (PR) para sugerir que suas modificações sejam incorporadas ao repositório original. Dessa forma, o mantenedor do projeto pode revisar suas mudanças e decidir se elas serão integradas.

#### Fluxo de Trabalho com Fork

1. **Fazer o Fork:**
No GitHub, acesse o repositório do projeto que deseja contribuir e clique no botão **Fork**. Isso criará uma bifurcação do projeto, ou seja, uma cópia do projeto na sua conta.
2. **Clonar o Repositório Forked:**
Depois de ter seu fork, você pode cloná-lo para o seu computador com o comando:

```
    git clone git@github.com:seu_usuario/nome-do-repositorio.git
```

1. **Realizar as Alterações:**
Com o repositório clonado, faça as modificações necessárias no seu ambiente local. Você pode criar uma nova branch para organizar melhor suas mudanças:

```
    git checkout -b minha-contribuicao
```

1. **Enviar as Alterações:**
Após testar e confirmar suas mudanças, envie os commits para o seu repositório remoto:

```
    git push origin minha-contribuicao
```

1. **Abrir um Pull Request:**
Com as alterações publicadas no seu fork, vá até o GitHub e abra um *Pull Request* no repositório original, solicitando que suas contribuições sejam avaliadas e possivelmente incorporadas ao projeto principal.

Utilizando o fork, você contribui de forma organizada e segura para projetos abertos, permitindo que suas alterações sejam avaliadas e integradas ao repositório original sem causar conflitos ou interferir diretamente no desenvolvimento do projeto. Essa abordagem é fundamental para a colaboração em larga escala e para a evolução contínua dos projetos de código aberto.

---

← [Criando e Gerenciando Pull Requests no GitHub](../m06-trabalhando-em-equipe-com-github-e-pull/da30-m06-a02-criando-e-gerenciando-pull-requests-no-github.md) · [Como o GitHub pode ser um portfólio para seus projetos?](../m07-criando-e-personalizando-o-perfil-no/da30-m07-a01-como-o-github-pode-ser-um-portfolio-para-seus.md) →
