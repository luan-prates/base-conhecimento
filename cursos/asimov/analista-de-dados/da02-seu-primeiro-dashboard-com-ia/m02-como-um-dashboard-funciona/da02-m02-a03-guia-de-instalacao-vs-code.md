---
tipo: material
curso: "Analista de Dados"
disciplina: "Seu Primeiro Dashboard com IA"
modulo: "Como um dashboard funciona?"
aula: 3
titulo: "Guia de Instalação – VS Code"
duracao: ""
status: material
conteudo_id: 87567
video_id: ""
temas: []
---

# Guia de Instalação – VS Code

[Analista de Dados](../../00-analista-de-dados.md) › [Seu Primeiro Dashboard com IA](../da02-seu-primeiro-dashboard-com-ia.md) › [Como um dashboard funciona?](da02-m02-como-um-dashboard-funciona.md)

← [Entendendo o código dentro de um dashboard](../m02-como-um-dashboard-funciona/da02-m02-a02-entendendo-o-codigo-dentro-de-um-dashboard.md) · [Como um dashboard profissional entrega os dados?](../m03-a-que-nivel-chegaremos-nessa-trilha/da02-m03-a01-como-um-dashboard-profissional-entrega-os-dados.md) →

Material: <https://drive.google.com/file/d/1wnk87dE-Buvqg5vAD4QK8BfnCWcKrrEm/view?usp=sharing>

## Conteúdo

O Visual Studio Code, ou simplesmente VS Code, é um editor de código gratuito e de código aberto desenvolvido pela Microsoft. Ele é leve, rápido e muito personalizável: com as extensões certas, você consegue programar em praticamente qualquer linguagem, como Python, JavaScript, HTML, entre outras. Não à toa, ele serve de base para outras IDEs populares, como o Cursor e o Antigravity. Está disponível para Windows, macOS e Linux. A seguir, veja como instalá-lo em cada sistema.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-1-1024x428.png)

#### Instalando no Windows

**Passo 1 — Baixe o Instalador**

Acesse [code.visualstudio.com/download](https://code.visualstudio.com/download) e clique no botão **“Windows”**. O navegador vai iniciar o download do arquivo `.exe`.

Na página de download, você vai notar que existem as versões **User Installer** e **System Installer**. O botão principal baixa o **User Installer**, que é o recomendado: ele não precisa de permissão de administrador e facilita as atualizações automáticas. O System Installer só é necessário se você quiser instalar o VS Code para todos os usuários do computador.

**Passo 2 — Execute o Instalador**

Abra o arquivo baixado. O assistente de instalação vai te guiar por algumas telas simples como: aceitar o termo de licença, escolher a pasta de destino e o atalho do menu Iniciar. Mantenha as opções padrão em todas elas.

> Preste atenção especial à tela **“Select Additional Tasks”** (imagem abaixo). Recomendamos marcar todas as opções:

- **Add “Open with Code” action to Windows Explorer file context menu**: permite abrir um arquivo no VS Code clicando com o botão direito sobre ele.
- **Add “Open with Code” action to Windows Explorer directory context menu**: permite abrir uma pasta inteira no VS Code clicando com o botão direito sobre ela.
- **Register Code as an editor for supported file types**: define o VS Code como editor para os tipos de arquivo suportados.
- **Add to PATH**: permite abrir o VS Code pelo terminal digitando `code`.

Clique em **Install** e aguarde a conclusão. Na última tela, deixe marcada a opção **“Launch Visual Studio Code”** e clique em **Finish**.

**Passo 3 — Abra o VS Code**

Ao abrir o VS Code pela primeira vez, você verá a tela de boas-vindas, com algumas sugestões de configuração inicial, como a escolha do tema de cores. Diferente de outras IDEs, **não é necessário criar uma conta** para usar o VS Code: ele já está pronto para uso assim que é aberto.

Se quiser, você pode fazer login com uma conta do **GitHub** ou da **Microsoft** clicando no ícone de perfil, no canto inferior esquerdo. Isso ativa o **Settings Sync**, que sincroniza suas configurações e extensões entre diferentes computadores. Esse passo é opcional.

Caso tenha dúvidas durante a instalação, temos um tutorial na plataforma com o processo completo: [Como instalar e configurar o VS Code no Windows](https://hub.asimov.academy/blog/como-instalar-e-configurar-o-vscode/).

#### Instalando no macOS

**Passo 1 — Baixe o Instalador**

Acesse [code.visualstudio.com/download](https://code.visualstudio.com/download) e clique no botão **“Mac”**. O navegador vai baixar um arquivo `.zip`, que funciona tanto em Macs com chip Apple Silicon (M1 ou superior) quanto em Macs com processador Intel.

**Passo 2 — Mova o VS Code para a Pasta Applications**

No Finder, dê duplo clique no arquivo `.zip` baixado para extraí-lo. Isso vai gerar o aplicativo **Visual Studio Code**. Arraste esse aplicativo até a pasta **Applications** para que ele fique disponível no Launchpad.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-2-1024x576.png)

Ao abrir o VS Code pela primeira vez, o macOS vai exibir um aviso informando que o app foi baixado da internet. Clique em **“Open”** para confirmar que deseja abri-lo.

**Passo 3 — Abra o VS Code e Adicione ao PATH**

Assim como no Windows, você verá a tela de boas-vindas e já pode começar a usar o VS Code, sem precisar criar uma conta.

> No macOS, o comando `code` no terminal não é configurado automaticamente. Para ativá-lo, abra o VS Code, pressione **Cmd + Shift + P** para abrir a **Command Palette**, digite **“Shell Command: Install ‘code’ command in PATH”** e pressione Enter. Depois, feche e abra o terminal novamente para que a mudança tenha efeito.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-3-1024x686.png)

Caso tenha dúvidas durante a instalação, temos um tutorial na plataforma com o processo completo: [Como instalar VS Code no macOS: guia completo](https://hub.asimov.academy/blog/como-instalar-vs-code-no-macos/).

#### Instalando no Linux

**Passo 1 — Baixe o Instalador**

Acesse [code.visualstudio.com/download](https://code.visualstudio.com/download) e escolha o formato de acordo com a sua distribuição: **.deb** (Debian, Ubuntu e derivados) ou **.rpm** (Fedora, Red Hat, openSUSE).

**Passo 2 — Instale pelo Terminal**

O procedimento de instalação varia de acordo com o formato baixado:

Se você baixou o **.deb** (Ubuntu/Debian), abra o terminal na pasta do download e execute:

```
sudo apt install ./code_*.deb
```

> Durante a instalação do `.deb`, o sistema pode perguntar se você deseja adicionar o repositório da Microsoft. Aceite, assim o VS Code passa a ser atualizado automaticamente junto com os outros pacotes do sistema.

Se você baixou o **.rpm** (Fedora/RHEL):

```
sudo dnf install ./code-*.rpm
```

Se preferir, também é possível instalar o VS Code via **Snap** (funciona na maioria das distribuições), sem precisar baixar nenhum arquivo:

```
sudo snap install --classic code
```

**Passo 3 — Abra o VS Code**

Após a instalação, abra o VS Code pelo menu de aplicativos da sua distribuição, ou digitando `code` no terminal. Assim como nos outros sistemas, ele já estará pronto para uso, sem necessidade de criar uma conta.

Caso tenha dúvidas durante a instalação, temos um tutorial na plataforma com o processo completo: [Como instalar VS Code no Linux: guia completo](https://hub.asimov.academy/blog/instalar-vs-code-no-linux/).

#### Acompanhando as Atualizações

O VS Code recebe atualizações com bastante frequência, e a melhor forma de acompanhar tudo que muda (novas funcionalidades, melhorias e correções) é pelas **Release Notes**, a página de notas de versão.

Para acessá-la, entre em [code.visualstudio.com/updates](https://code.visualstudio.com/updates). Lá você vai ver o resumo de cada versão, com os destaques das novidades. No menu lateral, é possível navegar pelo histórico de versões anteriores.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-4-1024x444.png)

Na maioria dos casos, o próprio VS Code se atualiza sozinho. Quando uma nova versão estiver disponível, um aviso vai aparecer no ícone de engrenagem, no canto inferior esquerdo, e basta clicar em **“Restart to Update”** para aplicá-la.

#### Documentação do VS Code

Um site de documentação é onde o próprio criador de uma ferramenta explica, em detalhes, como ela funciona, desde os conceitos mais básicos até configurações mais avançadas. A documentação é um recurso que você pode consultar sempre que tiver alguma dúvida sobre um recurso do VS Code ou quiser aprender algo novo sobre a ferramenta.

A documentação fica em [code.visualstudio.com/docs](https://code.visualstudio.com/docs). O conteúdo é organizado por temas no menu lateral esquerdo (como “Setup”, “Get Started”, “Configure”, “Edit Code”, entre outros), então você consegue navegar até o assunto que precisa. Se preferir, também há a possibilidade de usar a barra de pesquisa no topo da página e digitar o que você está procurando. O site irá mostrar todos os artigos relacionados.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/image-5-1024x462.png)

#### Pronto para Começar!

Com o VS Code instalado, você já pode começar a explorar. Se tiver alguma dúvida sobre como usar as funcionalidades, lembre-se que a **Documentação** está sempre disponível e as **Release Notes** te mantêm atualizado em tudo que for lançado.

Também temos um artigo completo no blog da Asimov Academy explicando o que é o VS Code, como ele funciona e como tirar o melhor proveito da ferramenta: [Visual Studio Code: guia completo para iniciantes em programação](https://hub.asimov.academy/blog/visual-studio-code-guia-completo-para-iniciantes-em-programacao/).

Bons estudos!

---

← [Entendendo o código dentro de um dashboard](../m02-como-um-dashboard-funciona/da02-m02-a02-entendendo-o-codigo-dentro-de-um-dashboard.md) · [Como um dashboard profissional entrega os dados?](../m03-a-que-nivel-chegaremos-nessa-trilha/da02-m03-a01-como-um-dashboard-profissional-entrega-os-dados.md) →
