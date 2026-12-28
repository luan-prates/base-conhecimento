---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Comece por aqui - Criando seu Time de Agentes no Claude"
modulo: "Curso Completo"
aula: 5
titulo: "Guia de Instalação — Claude Desktop"
duracao: ""
status: material
conteudo_id: 98477
video_id: ""
temas: []
---

# Guia de Instalação — Claude Desktop

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Comece por aqui - Criando seu Time de Agentes no Claude](../as01-comece-por-aqui-criando-seu-time-de-agentes.md) › [Curso Completo](as01-m01-curso-completo.md)

← [Instalação e planos](../m01-curso-completo/as01-m01-a04-instalacao-e-planos.md) · [Como a trilha funciona](../m01-curso-completo/as01-m01-a06-como-a-trilha-funciona.md) →

## Conteúdo

O Claude Desktop é o aplicativo de inteligência artificial da Anthropic para o seu computador. Ele permite usar o Claude diretamente no desktop, com uma interface intuitiva que não exige experiência prévia com tecnologia, e serve tanto para tarefas do dia a dia quanto para análise de dados, automação de processos e desenvolvimento de aplicativos inteligentes. Está disponível para Windows, macOS e Linux. A seguir, veja como instalá-lo em cada sistema.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/img01.png)

#### Instalando no Windows

**Passo 1 — Baixe o Instalador**

Acesse [claude.com/download](https://claude.com/download) e, na seção “Desktop”, clique em **“Download”** na linha do **Windows**. O navegador vai iniciar o download do arquivo de instalação (`Claude Setup.exe`).

**Passo 2 — Execute o Instalador**

Quando o download terminar, o arquivo aparecerá no histórico de downloads do navegador. Basta clicar sobre ele para iniciar o processo de instalação. O sistema começará automaticamente a instalar o Claude Desktop no seu computador.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/img02.png)

**Passo 3 — Abra o Claude e Crie sua Conta**

Com a instalação finalizada, o aplicativo será aberto e exibirá a tela inicial do Claude para Windows. Clique em **“Get started”** para iniciar a configuração da sua conta.

Em seguida, será necessário fazer login. A forma mais simples é clicar em **“Continue with Google”**, usando sua conta Google para entrar rapidamente na plataforma.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/img03.png)

Ao selecionar essa opção, uma página será aberta no navegador para autenticação. Confirme o login com sua conta Google e, quando solicitado, autorize a abertura do aplicativo clicando em **“Open Claude”**. Depois disso, o login será concluído automaticamente e você poderá retornar ao aplicativo.

Pronto! O Claude Desktop estará instalado e configurado no seu Windows e você já pode começar a usá-lo normalmente.

#### Instalando no macOS

**Passo 1 — Baixe e Abra o Instalador**

Acesse [claude.com/download](https://claude.com/download), localize a opção **macOS** e clique em **“Download”**. O navegador vai baixar o arquivo de instalação `Claude.dmg`.

Quando o download terminar, clique no arquivo `Claude.dmg` para abri-lo. Uma janela vai aparecer com o ícone do Claude e a pasta **Applications (Aplicativos)**. Arraste o ícone do Claude até a pasta **Applications** para copiá-lo e aguarde até que a instalação seja finalizada.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/img04.png)

**Passo 2 — Abra o Claude e Crie sua Conta**

Abra a pasta **Aplicativos** do seu Mac e abra o Claude. Caso apareça um aviso de segurança informando que o aplicativo foi baixado da internet, clique em **“Open”** para confirmar a abertura.

Com o aplicativo aberto, você verá a tela inicial do Claude para Mac. Clique em **“Get started”** para iniciar a configuração da sua conta.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/12/img05.png)

Assim como no Windows, a forma mais simples de fazer login é clicar em **“Continue with Google”** e usar sua conta Google. Uma página será aberta para autenticação. Faça login normalmente e autorize o acesso. Depois disso, você será redirecionado de volta ao aplicativo já com o login concluído.

Pronto! O Claude Desktop estará instalado e configurado no seu macOS.

#### Instalando no Linux

##### Requisitos

Para a instalação no Linux, alguns requisitos são necessários:

- Distribuição baseada em Debian: Ubuntu 22.04 ou superior, ou Debian 12 ou superior;
- Arquitetura x86_64 ou arm64.

Em distribuições não-Debian (Fedora, Arch etc.), utilize o [Claude Code](https://code.claude.com/docs). No Windows com WSL 2, instale o app do Windows e rode as sessões dentro da sua distribuição.

Além disso, o Cowork roda as tarefas em uma máquina virtual hospedada pelo app com QEMU e KVM. Você precisa de:

- Virtualização por hardware ativada na BIOS/UEFI;
- QEMU e firmware UEFI: `qemu-system-x86`, `ovmf` e `virtiofsd` (x86_64), ou `qemu-system-arm`, `qemu-efi-aarch64` e `virtiofsd` (arm64). O `apt install claude-desktop` já instala esses pacotes como recomendados;
- Acesso ao `/dev/kvm`: adicione seu usuário ao grupo `kvm` e depois saia e entre novamente na sessão:

```
sudo usermod -aG kvm $USER
```

```
sudo usermod -aG kvm $USER
```

Existem duas formas de instalar o Claude Desktop no Linux: pelo repositório apt (recomendada, pois as atualizações chegam junto com as do sistema) ou baixando o arquivo `.deb`.

##### Opção A — Instalação pelo Repositório apt

Nesta opção, basta copiar cada um dos comandos abaixo e colar no seu terminal.

**Passo 1 — Instale `curl` e `gnupg` (caso ainda não tenha)**

```
sudo apt install curl gnupg
```

```
sudo apt install curl gnupg
```

**Passo 2 — Baixe a chave de assinatura da Anthropic**

```
sudo curl -fsSLo /usr/share/keyrings/claude-desktop-archive-keyring.asc https://downloads.claude.ai/claude-desktop/key.asc
```

```
sudo curl -fsSLo /usr/share/keyrings/claude-desktop-archive-keyring.asc https://downloads.claude.ai/claude-desktop/key.asc
```

**Passo 3 — Confira a chave**

O fingerprint deve ser `31DDDE24DDFAB679F42D7BD2BAA929FF1A7ECACE`:

```
gpg --show-keys /usr/share/keyrings/claude-desktop-archive-keyring.asc
```

```
gpg --show-keys /usr/share/keyrings/claude-desktop-archive-keyring.asc
```

**Passo 4 — Registre o repositório**

```
echo "deb [arch=amd64,arm64 signed-by=/usr/share/keyrings/claude-desktop-archive-keyring.asc] https://downloads.claude.ai/claude-desktop/apt/stable stable main" | sudo tee /etc/apt/sources.list.d/claude-desktop.list
```

```
echo "deb [arch=amd64,arm64 signed-by=/usr/share/keyrings/claude-desktop-archive-keyring.asc] https://downloads.claude.ai/claude-desktop/apt/stable stable main" | sudo tee /etc/apt/sources.list.d/claude-desktop.list
```

**Passo 5 — Instale o pacote**

```
sudo apt update && sudo apt install claude-desktop
```

```
sudo apt update && sudo apt install claude-desktop
```

##### Opção B — Instalação por Arquivo .deb

Se não puder usar o repositório, baixe o arquivo `.deb` e instale com:

```
sudo apt install ./claude-desktop_*.deb
```

```
sudo apt install ./claude-desktop_*.deb
```

Se quiser evitar o registro automático do repositório, crie antes o arquivo `/etc/default/claude-desktop` com a linha `CLAUDE_DESKTOP_ADD_REPO="false"`. Sem o repositório, as atualizações não chegam sozinhas.

##### Passo Final — Abra o Claude e Crie sua Conta

Após a instalação, por qualquer um dos métodos acima, procure **Claude** no menu de aplicativos ou rode `claude-desktop` no terminal. Entre com sua conta Anthropic (assinatura do claude.ai ou SSO da sua organização) e ele estará pronto para uso.

##### Atualizar e Desinstalar

O app não se atualiza sozinho no Linux. As atualizações vêm junto com as do sistema:

```
sudo apt update && sudo apt upgrade
```

```
sudo apt update && sudo apt upgrade
```

Para desinstalar:

```
sudo apt remove claude-desktop
```

```
sudo apt remove claude-desktop
```

##### Problemas Comuns no Linux

| Problema / erro | Solução |
|---|---|
| “Unable to locate package” | Rode `sudo apt update` depois de adicionar o repositório e confira se `dpkg --print-architecture` mostra `amd64` ou `arm64`. |
| Login não é salvo | O app usa o chaveiro do sistema (GNOME Keyring ou KDE Wallet). Instale e desbloqueie um deles. No KDE Plasma, evite ter os dois instalados ao mesmo tempo. |
| “Cowork requires QEMU” / “KVM” | Instale os pacotes de QEMU, ative a virtualização na BIOS ou entre no grupo `kvm`, e reinicie o app. |
| “vhost_vsock” | Rode `sudo modprobe vhost_vsock`. Para carregar a cada boot: `echo vhost_vsock \| sudo tee /etc/modules-load.d/vhost_vsock.conf`. |
| Erro ao rodar como root | Abra o app com um usuário comum. |

Quaisquer dúvidas durante o processo de instalação no Linux também podem ser consultadas na documentação oficial do Claude: [Claude Desktop no Linux (beta)](https://code.claude.com/docs/en/desktop-linux).

#### Documentação e Changelog do Claude Desktop

O Claude Desktop tem documentação oficial mantida pela própria Anthropic, que explica em detalhes como o app funciona, desde a instalação até configurações mais avançadas. É o primeiro lugar que vale consultar sempre que surgir uma dúvida ou quando você quiser aprender algo novo sobre a ferramenta. As principais fontes são estas:

| Onde consultar | Para que serve |
|---|---|
| [Central de Ajuda da Anthropic](https://support.claude.com/) | Artigos de suporte em vários idiomas, incluindo português. Na coleção **Claude Desktop** você encontra, por exemplo, “Installing Claude Desktop”, guias de implantação para macOS e Windows, como usar servidores MCP locais e como usar o Quick Entry no Mac. |
| [Documentação do Cowork](https://claude.com/docs/cowork/overview) | Explica o Cowork, a parte do app voltada a tarefas mais longas e autônomas, e traz o changelog do app. |
| [Documentação do Claude Code no Desktop](https://code.claude.com/docs/en/desktop) | Referência da aba **Code**, onde o Claude Code roda dentro do app. |

Se preferir, use a barra de pesquisa da Central de Ajuda e digite o que você procura. O site mostra os artigos relacionados, o que facilita bastante quando você já sabe o termo ou recurso que quer encontrar.

##### Changelog e Notas de Versão

O Claude Desktop recebe atualizações com frequência, e a melhor forma de acompanhar o que muda é pelas notas de versão:

- [Changelog do Claude Desktop](https://claude.com/docs/cowork/claude-desktop-changelog): histórico por versão do app, com o resumo do que foi adicionado, alterado e corrigido em cada uma.
- [Notas de versão dos apps Claude](https://support.claude.com/en/articles/12138966-claude-release-notes): novidades por data, cobrindo o Claude na web, no desktop e no celular.
- [Changelog da aba Code](https://code.claude.com/docs/en/desktop-changelog): mudanças específicas do Claude Code dentro do app.

Vale lembrar que novas versões costumam ser liberadas de forma gradual e podem levar alguns dias para chegar a todos os usuários, então é normal não ver uma novidade logo depois de ela aparecer nas notas.

#### Pronto para Começar!

Com o Claude Desktop instalado e a sua conta configurada, você já pode explorar todos os seus recursos para otimizar tarefas, aumentar sua produtividade e facilitar o seu dia a dia! Se tiver alguma dúvida sobre como usar as funcionalidades, lembre-se que a Documentação e o Changelog estão sempre disponíveis para consulta. Bons estudos!

---

← [Instalação e planos](../m01-curso-completo/as01-m01-a04-instalacao-e-planos.md) · [Como a trilha funciona](../m01-curso-completo/as01-m01-a06-como-a-trilha-funciona.md) →
