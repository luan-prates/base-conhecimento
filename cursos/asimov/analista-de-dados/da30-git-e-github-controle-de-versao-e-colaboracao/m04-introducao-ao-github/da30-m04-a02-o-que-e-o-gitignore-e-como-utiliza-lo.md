---
tipo: material
curso: "Analista de Dados"
disciplina: "Git e GitHub - Controle de Versão e Colaboração"
modulo: "Introdução ao GitHub"
aula: 2
titulo: "O que é o .gitignore e como utilizá-lo"
duracao: ""
status: material
conteudo_id: 62603
video_id: ""
temas: []
---

# O que é o .gitignore e como utilizá-lo

[Analista de Dados](../../00-analista-de-dados.md) › [Git e GitHub - Controle de Versão e Colaboração](../da30-git-e-github-controle-de-versao-e-colaboracao.md) › [Introdução ao GitHub](da30-m04-introducao-ao-github.md)

← [O que é o GitHub e sua importância?](../m04-introducao-ao-github/da30-m04-a01-o-que-e-o-github-e-sua-importancia.md) · [Conectando um repositório no GitHub](../m04-introducao-ao-github/da30-m04-a03-conectando-um-repositorio-no-github.md) →

Material: <https://drive.google.com/file/d/1mMlJf_zLFwrwcqHQBIe_2SZjKy4Sk8yC/view?usp=sharing>

## Conteúdo

O arquivo **.gitignore** é uma ferramenta essencial no Git para indicar quais arquivos ou pastas devem ser ignorados pelo controle de versão. Quando você cria um repositório, seja no GitHub ou localmente, esse arquivo permite que você defina quais arquivos não serão rastreados, evitando que dados sensíveis, arquivos temporários ou dependências desnecessárias sejam enviados para o repositório remoto.

#### Qual a função do .gitignore?

A função principal do **.gitignore** é manter o repositório limpo e seguro. Ao ignorar arquivos desnecessários, você reduz o risco de expor informações confidenciais e torna o histórico de commits mais organizado. Por exemplo, você pode querer ignorar:

- Arquivos de configuração local;
- Arquivos de cache ou logs;
- Chaves de API, tokens ou outras credenciais sensíveis.

#### Exemplo prático

Imagine que você possui um arquivo contendo uma chave de API que não deve ser compartilhada. O conteúdo deste arquivo pode ser algo como:

```
API_KEY=123456789abcdef
```

Para garantir que este arquivo não seja enviado para o repositório, você deve listá-lo no **.gitignore**:

```
# Ignorar arquivo contendo chave de API.env
```

Nesse exemplo, o arquivo `.env` contém variáveis de ambiente, como chaves de API, e ao adicioná-lo ao **.gitignore**, garantimos que essas informações fiquem apenas no seu ambiente local.

#### Criação e utilização do .gitignore

Você não precisa esperar que o GitHub crie o arquivo **.gitignore** automaticamente. Você pode criá-lo localmente, seguindo estas etapas:

1. Crie um novo arquivo em seu projeto e nomeie-o como **.gitignore**.
2. Dentro dele, siga o padrão de listagem para ignorar arquivos ou pastas. Por exemplo:

```
   # Ignorar arquivos de ambiente   .env   # Ignorar diretórios de dependências   node_modules/   # Ignorar arquivos de log   *.log
```

1. Salve o arquivo e, ao fazer o commit, o Git já passará a ignorar os itens listados.

Com o **.gitignore**, você garante que somente os arquivos relevantes e seguros façam parte do repositório, facilitando o trabalho colaborativo e mantendo seu projeto mais organizado.

Essa aula em texto traz uma visão sobre o **.gitignore** e sua importância para o controle de versão. Agora, você já sabe como criar e configurar esse arquivo tanto localmente quanto utilizando as opções do GitHub, protegendo informações sensíveis e mantendo seu repositório limpo.

---

← [O que é o GitHub e sua importância?](../m04-introducao-ao-github/da30-m04-a01-o-que-e-o-github-e-sua-importancia.md) · [Conectando um repositório no GitHub](../m04-introducao-ao-github/da30-m04-a03-conectando-um-repositorio-no-github.md) →
