---
tipo: material
curso: "AI Designer"
disciplina: "O Método para Criar Designs Absurdos com IA"
modulo: "Ferramentas essenciais para a formação"
aula: 3
titulo: "Guia de Instalação — Antigravity"
duracao: ""
status: material
conteudo_id: 97663
video_id: ""
temas: []
---

# Guia de Instalação — Antigravity

[AI Designer](../../00-ai-designer.md) › [O Método para Criar Designs Absurdos com IA](../ad02-o-metodo-para-criar-designs-absurdos-com-ia.md) › [Ferramentas essenciais para a formação](ad02-m03-ferramentas-essenciais-para-a-formacao.md)

← [Usando o site Downloader 3.0](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a02-usando-o-site-downloader-3-0.md) · [Antigravity (e outras ferramentas para AI)](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a04-antigravity-e-outras-ferramentas-para-ai.md) →

Material: <https://drive.google.com/file/d/1-u-S5HIllqYXxweUAyLtafJz9EgJciUP/view?usp=sharing>

## Conteúdo

O Antigravity é uma IDE com inteligência artificial desenvolvida pelo Google, construída sobre a base do VS Code. Diferente de um assistente de código tradicional que apenas sugere linhas, ele funciona como um agente que planeja, executa e valida tarefas de desenvolvimento de ponta a ponta, atuando no editor, no terminal e no navegador. É alimentado pelo Gemini 3 e está disponível gratuitamente, em fase de preview, para Windows, macOS e Linux. A seguir, veja como instalá-lo em cada sistema.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img01-3-1024x576.png)

#### Instalando no Windows

**Passo 1 — Baixe o Instalador**

Acesse [antigravity.google/download](https://antigravity.google/download) e, na seção **“Antigravity IDE (Standalone)”**, clique em **“Download for x64”** (ou “Download for ARM64”, caso seu processador seja compatível). O navegador vai iniciar o download do arquivo `.exe`.

**Passo 2 — Execute o Instalador**

Dê duplo clique no arquivo baixado. Caso o **Windows Defender SmartScreen** exiba um aviso de segurança, clique em **“Mais informações”** e depois em **“Executar assim mesmo”**, isso é normal para instaladores baixados diretamente da internet.

O assistente de instalação vai te guiar por algumas telas simples, como a confirmação da pasta de destino (por padrão, `C:\Program Files\Google\Antigravity`). Mantenha as opções padrão e clique em **Instalar**.

**Passo 3 — Abra o Antigravity e Crie sua Conta**

Após a instalação, abra o Antigravity pelo Menu Iniciar. Na primeira execução, faça login com sua **Conta Google**, é assim que o Antigravity sincroniza suas configurações e libera o acesso aos agentes de IA.

Depois de logar, o ambiente estará pronto para uso. Caso tenha alguma dúvida na instalação, temos também um curso aqui na plataforma que mostra todo esse passo a passo de maneira bem simples: [Curso Dominando o Antigravity](https://hub.asimov.academy/curso/dominando-o-antigravity/).

#### Instalando no macOS

**Passo 1 — Baixe o Instalador**

Acesse [antigravity.google/download](https://antigravity.google/download) e clique em **“Download for Apple Silicon”** (Macs com chip M1 ou superior) ou **“Download for Intel”**, conforme o processador do seu Mac. O navegador vai baixar um arquivo `.dmg`.

**Passo 2 — Abra o Instalador**

Dê duplo clique no arquivo `.dmg` baixado para montá-lo. Uma janela vai abrir com o ícone do **Antigravity** e um atalho para a pasta **Applications**. Arraste o ícone do Antigravity até a pasta Applications para copiá-lo, e aguarde a barra de progresso da cópia terminar.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img02-3-1024x576.png)

Ao abrir o Antigravity pela primeira vez (pelo Launchpad ou pela pasta Applications), o macOS vai exibir um aviso avisando que o app foi baixado da internet. Clique em **“Open”** para confirmar que deseja abri-lo.

**Passo 3 — Abra o Antigravity e Crie sua Conta**

Em seguida, faça login com sua **Conta Google** para sincronizar suas configurações e liberar o acesso aos agentes de IA.

#### Instalando no Linux

Existem duas formas de instalar o Antigravity no Linux: baixando o pacote diretamente pelo navegador, ou instalando via terminal usando o repositório oficial.

##### Opção A — Instalação Normal (pelo Navegador)

**Passo 1 — Baixe o Instalador**

Acesse [antigravity.google/download](https://antigravity.google/download) e clique em **“Download for x64”** ou **“Download for ARM64”**, de acordo com a arquitetura do seu processador. O navegador vai baixar o pacote `.deb`, `.rpm` ou o `.AppImage`, dependendo da sua distribuição.

**Passo 2 — Instale pelo Terminal**

Abra o terminal na pasta do download e execute o comando correspondente ao formato baixado:

Para **.deb** (Ubuntu/Debian):

```
sudo apt install ./antigravity.deb
```

```
sudo apt install ./antigravity.deb
```

Para **.rpm** (Fedora/RHEL):

```
sudo dnf install ./antigravity.rpm
```

```
sudo dnf install ./antigravity.rpm
```

Para **AppImage** (qualquer distribuição):

```
chmod +x Antigravity-*.AppImage
./Antigravity-*.AppImage
```

```
chmod +x Antigravity-*.AppImage./Antigravity-*.AppImage
```

###### Opção B — Instalação via Repositório (Terminal)

Essa forma é indicada se você quiser que o Antigravity receba atualizações automáticas pelo gerenciador de pacotes da sua distribuição. Acesse [antigravity.google/download/linux](https://antigravity.google/download/linux) para copiar os comandos.

**Para distribuições baseadas em deb (Debian, Ubuntu):**

1. Adicione o repositório às fontes do sistema:

```
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://us-central1-apt.pkg.dev/doc/repo-signing-key.gpg | \
  sudo gpg --dearmor --yes -o /etc/apt/keyrings/antigravity-repo-key.gpg
echo "deb [signed-by=/etc/apt/keyrings/antigravity-repo-key.gpg] https://us-central1-apt.pkg.dev/projects/antigravity-auto-updater-dev/ antigravity-debian main" | \
  sudo tee /etc/apt/sources.list.d/antigravity.list > /dev/null
```

```
sudo mkdir -p /etc/apt/keyringscurl -fsSL https://us-central1-apt.pkg.dev/doc/repo-signing-key.gpg | \  sudo gpg --dearmor --yes -o /etc/apt/keyrings/antigravity-repo-key.gpgecho "deb [signed-by=/etc/apt/keyrings/antigravity-repo-key.gpg] https://us-central1-apt.pkg.dev/projects/antigravity-auto-updater-dev/ antigravity-debian main" | \  sudo tee /etc/apt/sources.list.d/antigravity.list > /dev/null
```

1. Atualize o cache de pacotes:

```
sudo apt update
```

```
sudo apt update
```

1. Instale o pacote:

```
sudo apt install antigravity
```

```
sudo apt install antigravity
```

**Para distribuições baseadas em rpm (Red Hat, Fedora, SUSE):**

1. Adicione o repositório:

```
sudo tee /etc/yum.repos.d/antigravity.repo << EOL
[antigravity-rpm]
name=Antigravity RPM Repository
baseurl=https://us-central1-yum.pkg.dev/projects/antigravity-auto-updater-dev/antigravity-rpm
enabled=1
gpgcheck=0
EOL
```

```
sudo tee /etc/yum.repos.d/antigravity.repo << EOL[antigravity-rpm]name=Antigravity RPM Repositorybaseurl=https://us-central1-yum.pkg.dev/projects/antigravity-auto-updater-dev/antigravity-rpmenabled=1gpgcheck=0EOL
```

1. Atualize o cache de pacotes:

```
sudo dnf makecache
```

```
sudo dnf makecache
```

1. Instale o pacote:

```
sudo dnf install antigravity
```

```
sudo dnf install antigravity
```

**Passo 3 — Abra o Antigravity e Crie sua Conta**

Após a instalação, por qualquer um dos métodos acima, abra o Antigravity e faça login com sua **Conta Google** para sincronizar suas configurações e liberar o acesso aos agentes de IA.

#### Utilizando o Antigravity na sua IDE

Se você já tem um editor de código e não quer trocar de ambiente, não precisa instalar o Antigravity como aplicativo separado, ele também está disponível como **extensão** para os principais editores do mercado. Assim, você leva os agentes autônomos do Antigravity direto para a IDE que já usa no dia a dia.

Acesse [antigravity.google/download](https://antigravity.google/download) e desça a página até a seção **“Antigravity for IDEs”**. Lá você encontra extensões oficiais para VS Code, Visual Studio, JetBrains, Zed e Xcode.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img03-2-1024x534.png)

Basta clicar em **“View Docs”** no card do editor desejado para acessar o guia oficial de instalação da extensão correspondente. Essa é uma boa alternativa para quem quer testar os agentes do Antigravity sem migrar totalmente de editor, ou para quem já tem um fluxo de trabalho configurado em outra IDE.

#### Documentação e Changelog do Antigravity

Ao clicar em **“View Docs”** em qualquer um dos cards de IDE mencionados na seção anterior, ou acessando através do site [antigravity.google/docs/ide/overview/](https://antigravity.google/docs/ide/overview/) você é direcionado para a documentação oficial do Antigravity. Um site de documentação é onde o próprio criador de uma ferramenta explica, em detalhes, como ela funciona, desde os conceitos mais básicos até configurações mais avançadas. É um recurso que você pode consultar sempre que tiver alguma dúvida sobre um recurso do Antigravity ou quiser aprender algo novo sobre a ferramenta.

No menu lateral esquerdo, o conteúdo é organizado por temas, como **“Getting Started”**, **“Features”**, **“Artifacts”**, **“Browser”**, entre outros. Dentro da seção **“IDE Extensions”**, por exemplo, você encontra uma página dedicada para cada editor com o passo a passo específico de instalação e configuração da extensão para aquele ambiente.

Se preferir, também há a possibilidade de usar a barra de pesquisa no topo da página e digitar o que você está procurando. O site irá mostrar todos os artigos relacionados, o que facilita bastante quando você já sabe exatamente o termo ou recurso que quer encontrar.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img04-2-1024x576.png)

O Antigravity recebe atualizações com bastante frequência, e a melhor forma de acompanhar tudo que muda é pelo **Changelog**, disponível na própria documentação.

O Changelog é organizado em abas, separadas por produto: **Antigravity 2.0**, **Antigravity CLI**, **Antigravity SDK** e **Antigravity IDE**, esta última sendo a que interessa para quem instalou o aplicativo conforme este guia. Basta clicar na aba correspondente para ver o histórico de versões e o resumo de cada atualização.

Vale lembrar que novas versões são liberadas de forma gradual e podem levar alguns dias para chegar a todos os usuários, então é normal que você não veja uma atualização recém-lançada imediatamente após ela aparecer no Changelog.

#### Pronto para Começar!

Com o Antigravity instalado e a sua conta configurada, você já pode começar a explorar os agentes de IA direto no seu fluxo de desenvolvimento. Se tiver alguma dúvida sobre como usar as funcionalidades, lembre-se que a **Documentação** e o **Changelog** estão sempre disponíveis para consulta.

Se quiser se aprofundar mais no assunto antes de colocar a mão na massa, também temos um artigo completo no blog da Asimov Academy explicando o que é o Antigravity, como ele funciona e como tirar o melhor proveito da ferramenta: [Google Antigravity: o que é, como funciona e por que ele está chamando tanta atenção](https://hub.asimov.academy/blog/google-antigravity/).

---

← [Usando o site Downloader 3.0](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a02-usando-o-site-downloader-3-0.md) · [Antigravity (e outras ferramentas para AI)](../m03-ferramentas-essenciais-para-a-formacao/ad02-m03-a04-antigravity-e-outras-ferramentas-para-ai.md) →
