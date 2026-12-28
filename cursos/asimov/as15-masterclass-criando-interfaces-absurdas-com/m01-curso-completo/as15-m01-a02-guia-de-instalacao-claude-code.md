---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Masterclass Criando Interfaces Absurdas com IA"
modulo: "Curso Completo"
aula: 2
titulo: "Guia de Instalação – Claude Code"
duracao: ""
status: material
conteudo_id: 97372
video_id: ""
temas: []
---

# Guia de Instalação – Claude Code

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Masterclass Criando Interfaces Absurdas com IA](../as15-masterclass-criando-interfaces-absurdas-com.md) › [Curso Completo](as15-m01-curso-completo.md)

← [Masterclass Criando Interfaces Absurdas com IA](../m01-curso-completo/as15-m01-a01-masterclass-criando-interfaces-absurdas-com-ia.md) · [Gerando a Chave de Acesso do OpenRouter](../m01-curso-completo/as15-m01-a03-gerando-a-chave-de-acesso-do-openrouter.md) →

## Conteúdo

O Claude Code é a ferramenta de programação com inteligência artificial da Anthropic que funciona diretamente no seu terminal. Você abre a pasta do seu projeto, conversa com o Claude e ele ajuda a explorar o código, escrever, corrigir e alterar arquivos. Está disponível para Windows, macOS e Linux. A seguir, veja os pré-requisitos e como instalá-lo em cada sistema.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/image-2-1024x576.png)

#### Pré-requisitos

Antes de instalar, confirme se o seu computador e a sua conta atendem ao que o Claude Code pede:

| Item | O que é necessário |
|---|---|
| Sistema operacional | macOS 13.0 ou superior; Windows 10 versão 1809 ou superior (ou Windows Server 2019+); Ubuntu 20.04+; Debian 10+; Alpine Linux 3.19+ |
| Hardware | 4 GB ou mais de RAM; processador x64 ou ARM64 |
| Internet | Conexão obrigatória (o instalador baixa os arquivos de `downloads.claude.ai`) |
| Terminal | Bash, Zsh, PowerShell ou CMD |
| Região | Países atendidos pela Anthropic ([ver lista](https://www.anthropic.com/supported-countries)) |
| Conta | Pro, Max, Team, Enterprise ou Console. **O plano gratuito do claude.ai não inclui o Claude Code.** Também é possível usar provedores como Amazon Bedrock, Google Cloud ou Microsoft Foundry. |

Com o instalador recomendado (nativo), **você não precisa instalar Node.js**. Ele só é exigido (versão 22 ou superior) se você escolher instalar pelo npm.

> **Prefere uma interface gráfica?** Existe também o app Desktop do Claude, que permite usar o Claude Code sem o terminal, para macOS, Windows e Linux. Neste guia, vamos usar o terminal.

#### Instalando no Windows

**Passo 1 — Abra o PowerShell**

Clique no menu Iniciar, digite **PowerShell** e abra o **Windows PowerShell**. Não é necessário executar como Administrador.

Você sabe que está no PowerShell quando o início da linha mostra `PS C:\...>`. Se aparecer só `C:\...>` (sem o `PS`), você está no CMD, que usa um comando diferente (veja mais abaixo).

**Passo 2 — Execute o comando de instalação**

Copie, cole no PowerShell e pressione Enter:

```
irm <a href="https://claude.ai/install.ps1">https://claude.ai/install.ps1</a> | iex
```

```
irm <a href="https://claude.ai/install.ps1">https://claude.ai/install.ps1</a> | iex
```

O instalador não mostra barra de progresso enquanto baixa o Claude Code. Aguarde até o prompt voltar.

**Passo 3 — Instale o Git for Windows (recomendado)**

O Git for Windows é opcional, mas recomendado. Sem ele, o Claude Code executa comandos pelo PowerShell. Com ele, o Claude Code passa a usar o Git Bash, o que ajuda com scripts baseados em Bash.

Acesse o [git](https://git-scm.com/install/windows), baixe o instalador e, durante a instalação, mantenha marcada a opção de adicionar o Git ao PATH. Depois, reinicie o terminal.

**Passo 4 — Confirme a instalação**

Feche o PowerShell, abra um novo e digite:

```
claude --version
```

```
claude --version
```

Se tudo deu certo, o terminal exibe um número de versão, como `2.1.211 (Claude Code)`.

**Passo 5 — Abra o Claude Code e faça login**

No terminal, entre na pasta do seu projeto e execute `claude`:

```
cd C:\caminho\da\sua\pasta
claude
```

```
cd C:\caminho\da\sua\pastaclaude
```

Na primeira vez, o Claude Code abre o navegador para você entrar com a sua conta (Pro, Max, Team, Enterprise ou Console). Depois de autenticar, volte ao terminal: ele já estará pronto para uso.

##### Outras Formas de Instalar no Windows

**CMD (Prompt de Comando):**

```
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

```
curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd
```

**WinGet:**

```
winget install Anthropic.ClaudeCode
```

```
winget install Anthropic.ClaudeCode
```

O WinGet não atualiza sozinho. De vez em quando, rode `winget upgrade Anthropic.ClaudeCode`.

**WSL (Windows Subsystem for Linux):** abra o terminal da sua distribuição WSL e siga os passos da seção “Instalando no Linux”. Instale e use o `claude` sempre dentro do WSL, nunca pelo PowerShell ou CMD.

#### Instalando no macOS

**Passo 1 — Abra o Terminal e Execute o Comando de Instalação**

Entre no **Terminal**, copie e cole o comando abaixo e pressione Enter:

```
curl -fsSL https://claude.ai/install.sh | bash
```

```
curl -fsSL https://claude.ai/install.sh | bash
```

O comando funciona tanto em Macs com chip Apple Silicon (M1 ou superior) quanto em Macs com processador Intel. Assim como no Windows, não há barra de progresso durante o download.

**Passo 2 — Confirme a Instalação**

Feche o Terminal, abra um novo e digite:

```
claude --version
```

```
claude --version
```

Se aparecer o número da versão, a instalação funcionou.

Se o Terminal responder `zsh: command not found: claude`, a pasta de instalação (`~/.local/bin`) ainda não está no seu PATH. Rode os dois comandos abaixo, um de cada vez:

```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrcsource ~/.zshrc
```

Depois, rode `claude --version` de novo.

**Passo 3 — Abra o Claude Code e Faça Login**

Entre na pasta do seu projeto e execute `claude`:

```
cd ~/caminho/da/sua/pasta
claude
```

```
cd ~/caminho/da/sua/pastaclaude
```

Na primeira vez, o navegador será aberto para você entrar com a sua conta. Depois de autenticar, volte ao Terminal: o Claude Code já estará pronto.

##### Outra Forma de Instalar no macOS: Homebrew

Se você já usa o Homebrew, pode instalar assim:

```
brew install --cask claude-code
```

```
brew install --cask claude-code
```

Existem dois casks: `claude-code` (canal **stable**, normalmente cerca de uma semana atrás da última versão, pulando versões com problemas graves) e `claude-code@latest` (recebe cada versão assim que é lançada). O Homebrew não atualiza sozinho: use `brew upgrade claude-code` (ou `brew upgrade claude-code@latest`).

#### Instalando no Linux

**Passo 1 — Abra o Terminal e Execute o Comando de Instalação**

Abra o terminal da sua distribuição pelo menu de aplicativos. A documentação lista como suportados Ubuntu 20.04+, Debian 10+ e Alpine Linux 3.19+. Há também repositórios oficiais para Fedora e RHEL.

Copie, cole no terminal e pressione Enter:

```
curl -fsSL https://claude.ai/install.sh | bash
```

```
curl -fsSL https://claude.ai/install.sh | bash
```

Se o terminal responder que o `curl` não foi encontrado, instale-o primeiro com o gerenciador de pacotes da sua distribuição (no Ubuntu/Debian: `sudo apt install curl`).

**Passo 3 — Confirme a Instalação**

Feche o terminal, abra um novo e digite:

```
claude --version
```

```
claude --version
```

Se aparecer `claude: command not found`, adicione `~/.local/bin` ao PATH. No Bash (padrão na maioria das distribuições):

```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

```
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrcsource ~/.bashrc
```

Se você usa Zsh, troque `~/.bashrc` por `~/.zshrc`.

**Passo 4 — Abra o Claude Code e Faça Login**

Entre na pasta do seu projeto e execute `claude`:

```
cd ~/caminho/da/sua/pasta
claude
```

```
cd ~/caminho/da/sua/pastaclaude
```

Na primeira vez, o navegador será aberto para você entrar com a sua conta. Se você estiver em um servidor sem navegador, no WSL2 ou via SSH, o terminal mostra uma URL: copie e abra no navegador do seu computador. Depois de entrar, copie o código exibido e cole no terminal quando ele pedir.

##### Outras Formas de Instalar no Linux

Se preferir instalar pelo gerenciador de pacotes do sistema, a Anthropic mantém repositórios assinados. Os comandos abaixo usam o canal **stable**.

**Debian / Ubuntu (apt):**

```
sudo apt install curl gnupg
sudo install -d -m 0755 /etc/apt/keyrings
sudo curl -fsSL https://downloads.claude.ai/keys/claude-code.asc \
  -o /etc/apt/keyrings/claude-code.asc
gpg --show-keys /etc/apt/keyrings/claude-code.asc
```

```
sudo apt install curl gnupgsudo install -d -m 0755 /etc/apt/keyringssudo curl -fsSL https://downloads.claude.ai/keys/claude-code.asc \  -o /etc/apt/keyrings/claude-code.ascgpg --show-keys /etc/apt/keyrings/claude-code.asc
```

Confira se a impressão digital exibida é `31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE`. Se for, continue:

```
echo "deb [signed-by=/etc/apt/keyrings/claude-code.asc] https://downloads.claude.ai/claude-code/apt/stable stable main" \
  | sudo tee /etc/apt/sources.list.d/claude-code.list
sudo apt update
sudo apt install claude-code
```

```
echo "deb [signed-by=/etc/apt/keyrings/claude-code.asc] https://downloads.claude.ai/claude-code/apt/stable stable main" \  | sudo tee /etc/apt/sources.list.d/claude-code.listsudo apt updatesudo apt install claude-code
```

**Fedora / RHEL (dnf):**

```
sudo tee /etc/yum.repos.d/claude-code.repo <<'EOF'
[claude-code]
name=Claude Code
baseurl=https://downloads.claude.ai/claude-code/rpm/stable
enabled=1
gpgcheck=1
gpgkey=https://downloads.claude.ai/keys/claude-code.asc
EOF
sudo dnf install claude-code
```

```
sudo tee /etc/yum.repos.d/claude-code.repo <<'EOF'[claude-code]name=Claude Codebaseurl=https://downloads.claude.ai/claude-code/rpm/stableenabled=1gpgcheck=1gpgkey=https://downloads.claude.ai/keys/claude-code.ascEOFsudo dnf install claude-code
```

Na primeira instalação, o dnf pede para confirmar a impressão digital da chave. Ela deve ser `31DD DE24 DDFA B679 F42D 7BD2 BAA9 29FF 1A7E CACE`.

**Alpine (apk):**

```
wget -O /etc/apk/keys/claude-code.rsa.pub \
  https://downloads.claude.ai/keys/claude-code.rsa.pub
echo "https://downloads.claude.ai/claude-code/apk/stable" >> /etc/apk/repositories
apk add claude-code
```

```
wget -O /etc/apk/keys/claude-code.rsa.pub \  https://downloads.claude.ai/keys/claude-code.rsa.pubecho "https://downloads.claude.ai/claude-code/apk/stable" >> /etc/apk/repositoriesapk add claude-code
```

**Instalador nativo no Alpine:** o Alpine não traz `bash` nem `curl`, e o Claude Code precisa de `libgcc`, `libstdc++` e `ripgrep`. Instale tudo com:

```
apk add bash curl libgcc libstdc++ ripgrep
```

```
apk add bash curl libgcc libstdc++ ripgrep
```

Depois, no arquivo `settings.json` do Claude Code, defina `USE_BUILTIN_RIPGREP` como `0`:

```
{
  "env": {
    "USE_BUILTIN_RIPGREP": "0"
  }
}
```

```
{  "env": {    "USE_BUILTIN_RIPGREP": "0"  }}
```

#### Acompanhando as Atualizações

O Claude Code recebe atualizações com bastante frequência. A melhor forma de acompanhar tudo que muda (novos recursos, melhorias e correções) é pelo [Claude Code Changelog](https://code.claude.com/docs/en/changelog), a página de notas de versão.

Quanto à atualização em si, depende de como você instalou:

| Como você instalou | Como atualiza |
|---|---|
| Instalador nativo (`curl`, PowerShell ou CMD) | Automaticamente, em segundo plano. A nova versão passa a valer na próxima vez que você abrir o Claude Code |
| Homebrew | Manualmente: `brew upgrade claude-code` (ou `brew upgrade claude-code@latest`) |
| WinGet | Manualmente: `winget upgrade Anthropic.ClaudeCode` |
| apt, dnf ou apk | Manualmente, pelo upgrade normal do sistema, por exemplo `sudo apt update && sudo apt upgrade claude-code` |

Para aplicar uma atualização na hora, sem esperar a verificação automática, rode no terminal:

```
claude update
```

```
claude update
```

Se quiser receber versões um pouco mais testadas, é possível mudar o canal de atualização para `stable` (versão com cerca de uma semana de idade) dentro do Claude Code, em `/config` → **Auto-update channel**. O padrão é `latest`, que recebe as novidades assim que são lançadas.

#### Se Algo Não Funcionar

O comando `claude doctor` mostra um diagnóstico da instalação e da configuração, sem abrir uma sessão:

```
claude doctor
```

```
claude doctor
```

Os problemas mais comuns:

- **`claude` não é reconhecido:** feche e abra um novo terminal. Se continuar, a pasta de instalação não está no PATH (veja o Passo 3 do macOS e do Linux). No Windows, a pasta é `%USERPROFILE%\.local\bin`.
- **`'irm' is not recognized`:** você está no CMD. Abra o PowerShell, ou use o comando do CMD.
- **`The token '&&' is not a valid statement separator`:** você está no PowerShell, mas rodou o comando do CMD. Use `irm https://claude.ai/install.ps1 | iex`.
- **Erro 403 ou `syntax error near unexpected token '<'`:** o servidor devolveu uma página em vez do script. Pode ser instabilidade temporária, bloqueio de proxy/firewall ou país sem suporte. Tente de novo em alguns minutos ou use o Homebrew (macOS) ou o WinGet (Windows).
- **Aviso `Killed` durante a instalação no Linux:** o servidor ficou sem memória. O instalador precisa de cerca de 512 MB livres.

Para a lista completa de erros e correções, consulte a [página de solução de problemas](https://code.claude.com/docs/en/troubleshoot-install).

#### Documentação do Claude Code

Um site de documentação é onde o próprio criador de uma ferramenta explica, em detalhes, como ela funciona, desde os conceitos mais básicos até configurações mais avançadas. É um recurso que você pode consultar sempre que tiver alguma dúvida sobre o Claude Code ou quiser aprender algo novo sobre a ferramenta.

A documentação fica em **[code.claude.com/docs](https://code.claude.com/docs/en/overview)**. Dois bons pontos de partida:

- **Overview:** apresenta o Claude Code como ferramenta de programação com IA disponível no terminal, em IDEs, no app desktop e no navegador: [code.claude.com/docs/en/overview](https://code.claude.com/docs/en/overview);
- **Quickstart:** mostra como instalar, fazer login e usar o Claude Code para explorar uma base de código e fazer a primeira alteração: [code.claude.com/docs/en/quickstart](https://code.claude.com/docs/en/quickstart).

A instalação avançada (versão específica, verificação de integridade, desinstalação) está em [code.claude.com/docs/en/setup](https://code.claude.com/docs/en/setup).

#### Pronto para Começar!

Com o Claude Code instalado e a sua conta configurada, você já pode começar a explorar. Abra o terminal na pasta de um projeto, digite `claude` e converse com ele. Se tiver alguma dúvida, lembre-se de que a Documentação está sempre disponível, o Changelog te mantém atualizado em tudo que for lançado e o `claude doctor` ajuda a diagnosticar problemas.

Bons estudos!

---

← [Masterclass Criando Interfaces Absurdas com IA](../m01-curso-completo/as15-m01-a01-masterclass-criando-interfaces-absurdas-com-ia.md) · [Gerando a Chave de Acesso do OpenRouter](../m01-curso-completo/as15-m01-a03-gerando-a-chave-de-acesso-do-openrouter.md) →
