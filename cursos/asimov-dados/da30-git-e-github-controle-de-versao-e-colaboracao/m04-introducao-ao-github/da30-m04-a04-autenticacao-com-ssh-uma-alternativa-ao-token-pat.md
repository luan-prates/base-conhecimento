---
tipo: material
curso: "Analista de Dados"
disciplina: "Git e GitHub - Controle de Versão e Colaboração"
modulo: "Introdução ao GitHub"
aula: 4
titulo: "Autenticação com SSH: Uma Alternativa ao Token PAT"
duracao: ""
status: material
conteudo_id: 62604
video_id: ""
temas: []
---

# Autenticação com SSH: Uma Alternativa ao Token PAT

[Analista de Dados](../../00-analista-de-dados.md) › [Git e GitHub - Controle de Versão e Colaboração](../da30-git-e-github-controle-de-versao-e-colaboracao.md) › [Introdução ao GitHub](da30-m04-introducao-ao-github.md)

← [Conectando um repositório no GitHub](../m04-introducao-ao-github/da30-m04-a03-conectando-um-repositorio-no-github.md) · [Clonando e colaborando com repositórios existentes](../m04-introducao-ao-github/da30-m04-a05-clonando-e-colaborando-com-repositorios-existentes.md) →

Material: <https://drive.google.com/file/d/1mMlJf_zLFwrwcqHQBIe_2SZjKy4Sk8yC/view?usp=sharing>

## Conteúdo

#### 3.5 Autenticação com SSH: Uma Alternativa ao Token PAT

Como vimos anteriormente, o **token PAT** serve para autenticar operações com o GitHub, permitindo que você execute comandos e acesse seus repositórios de forma segura e prática. Entretanto, existe outra abordagem que também garante segurança e facilidade de uso: a autenticação via **chave SSH**.

#### Por que utilizar a chave SSH?

A chave SSH é uma ferramenta que cria uma conexão criptografada entre o seu computador e o GitHub. Ao gerar um par de chaves (pública e privada), você adiciona a chave pública à sua conta no GitHub, enquanto a chave privada permanece protegida em seu dispositivo. Assim, sempre que você interagir com um repositório, o GitHub verifica essa correspondência e permite o acesso sem a necessidade de digitar senhas ou tokens.

#### Exemplo prático

Ao clonar um repositório com SSH, o comando seria:

```
git clone git@github.com:usuario/nome-do-repositorio.git
```

Esse método é especialmente útil para quem prefere uma abordagem mais direta e evita a necessidade de atualizar tokens periodicamente.

#### Criando sua chave SSH localmente

Você pode criar a chave SSH localmente seguindo estes passos:

1. **Gerar o par de chaves SSH:**
Abra o terminal e execute o comando abaixo, substituindo `"seu_email@exemplo.com"` pelo seu e-mail:

```
   ssh-keygen -t ed25519 -C "seu_email@exemplo.com"
```

Caso seu sistema não suporte o algoritmo `ed25519`, utilize:

```
   ssh-keygen -t rsa -b 4096 -C "seu_email@exemplo.com"
```

1. **Salvar a chave:**
Durante o processo, aceite o local padrão (geralmente, `~/.ssh/id_ed25519` ou `~/.ssh/id_rsa`) e defina uma senha para maior segurança, se desejar.
2. **Adicionar a chave ao agente SSH:**
Inicie o agente SSH e adicione sua chave:

```
   eval "$(ssh-agent -s)"   ssh-add ~/.ssh/id_ed25519
```

1. **Copiar a chave pública:**
Para copiar a chave pública e adicioná-la à sua conta do GitHub, utilize:

```
   cat ~/.ssh/id_ed25519.pub
```

1. **Adicionar a chave ao GitHub:**
Vá até as configurações da sua conta no GitHub, na seção “SSH and GPG keys”, clique em “New SSH key”, cole a chave pública e salve.

Com a chave SSH configurada, suas operações com o GitHub se tornam ainda mais seguras e práticas, oferecendo uma alternativa robusta ao uso do token PAT. Ambas as abordagens visam facilitar a autenticação, mas a escolha entre elas depende das suas preferências e necessidades no gerenciamento dos repositórios.

---

← [Conectando um repositório no GitHub](../m04-introducao-ao-github/da30-m04-a03-conectando-um-repositorio-no-github.md) · [Clonando e colaborando com repositórios existentes](../m04-introducao-ao-github/da30-m04-a05-clonando-e-colaborando-com-repositorios-existentes.md) →
