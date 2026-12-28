---
tipo: material
curso: "Engenheiro de Agentes de IA"
disciplina: "Coder Toolbox - Conceitos essenciais para programar com IA"
modulo: "Módulo 1 - Preparando sua máquina para programar com IA"
aula: 8
titulo: "Guia de Instalação – Git"
duracao: ""
status: material
conteudo_id: 86813
video_id: ""
temas: []
---

# Guia de Instalação – Git

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Coder Toolbox - Conceitos essenciais para programar com IA](../as14-coder-toolbox-conceitos-essenciais-para.md) › [Módulo 1 - Preparando sua máquina para programar com IA](as14-m01-modulo-1-preparando-sua-maquina-para.md)

← [Versionamento de projetos com Git](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a07-versionamento-de-projetos-com-git.md) · [Quiz 1 — Ambiente, Bibliotecas, Erros e Versionamento com Git](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a09-quiz-1-ambiente-bibliotecas-erros-e-versionamento.md) →

Material: <https://drive.google.com/file/d/1P_XtmsF-DtwOBv0iTt_RvPygKnnahYf3/view?usp=sharing>

## Conteúdo

O Git é um sistema de controle de versão distribuído, usado para acompanhar o histórico de alterações em arquivos e colaborar em projetos de forma organizada. Ele é a base de plataformas como GitHub, GitLab e Bitbucket, e está disponível para Windows, macOS e Linux. A seguir, veja como instalá-lo em cada sistema.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img01-4.png)

#### Instalando no Windows

**Passo 1 — Baixe o Instalador**

Acesse [git-scm.com](https://git-scm.com/install/windows) e clique em **“Download for Windows”**. O site detecta seu sistema automaticamente e inicia o download do instalador mais recente (arquivo `.exe`).

**Passo 2 — Execute o Instalador**

Abra o arquivo baixado. O instalador (Git Setup) vai te guiar por diversas telas de configuração. Na maioria delas, dá para manter as opções padrão, mas preste atenção especial a uma:

> **“Adjusting your PATH environment”**: mantenha selecionada a opção recomendada **“Git from the command line and also from 3rd-party software”**, isso permite abrir o Git pelo terminal digitando `git`.

Nas demais telas, apenas clique em Next mantendo as opções padrão e, por fim, clique em Install.

**Passo 3 — Verifique a Instalação**

Abra um terminal. Para isso, pressione a tecla **Windows**, digite `cmd` (para o Prompt de Comando) ou `powershell` e tecle **Enter**. Se preferir, você também pode usar o **Git Bash**, instalado junto com o Git, procurando por “Git Bash” no menu Iniciar.

Com o terminal aberto, digite:

```
git --version
```

```
git --version
```

Se tudo estiver certo, o terminal vai mostrar o número da versão instalada.

#### Instalando no macOS

No macOS existem duas formas comuns de instalar o Git, escolha a que preferir. Em ambas você vai usar o **Terminal**: para abri-lo, pressione **Command + Espaço** para abrir o Spotlight, digite `Terminal` e tecle **Enter**. Você também pode encontrá-lo em **Aplicativos > Utilitários > Terminal**.

**Opção A — Via Xcode Command Line Tools**

Abra o Terminal e digite `git --version`. Caso o Git ainda não esteja instalado, o macOS vai abrir automaticamente uma janela sugerindo a instalação das **Xcode Command Line Tools**, que já incluem o Git. Clique em **Install** e aguarde a conclusão do download (pode levar alguns minutos).

**Opção B — Via Homebrew**

Se você já usa o gerenciador de pacotes **Homebrew**, abra o Terminal e execute:

```
brew install git
```

```
brew install git
```

**Verifique a Instalação**

Abra o Terminal e digite `git --version` para confirmar que a instalação foi concluída com sucesso.

#### Instalando no Linux

No Linux, o Git é instalado diretamente pelo gerenciador de pacotes da distribuição. O procedimento de instalação pode ser feito das seguintes formas:

**Ubuntu/Debian**

```
sudo apt update
sudo apt install git
```

```
sudo apt updatesudo apt install git
```

**Fedora/RHEL**

```
sudo dnf install git
```

```
sudo dnf install git
```

**Verifique a Instalação**

Digite `git --version` novamente para confirmar que a instalação foi concluída com sucesso.

#### Configurando sua Identidade (Todos os Sistemas)

Depois de instalado, é essencial configurar seu nome e e-mail. Essas informações ficam registradas em cada alteração (commit) que você fizer:

```
git config --global user.name "Seu Nome"
git config --global user.email "seuemail@exemplo.com"
```

```
git config --global user.name "Seu Nome"git config --global user.email "seuemail@exemplo.com"
```

> 💡 Dica: use um mesmo e-mail que você acessará depois a sua conta no GitHub, assim seus commits ficam automaticamente associados ao seu perfil nessas plataformas.

#### Documentação do Git

O Git também tem uma documentação oficial completa, disponível em [git-scm.com/doc](https://git-scm.com/docs). Lá você encontra o **Pro Git Book**, um livro gratuito e completo sobre o Git, além de uma referência rápida para cada comando.![imagem](https://hub.asimov.academy/wp-content/uploads/2026/09/img02-4-1024x552.png)

#### Pronto para Começar!

Com o Git instalado e sua identidade configurada, você já pode começar a versionar seus projetos.

Se tiver alguma dúvida sobre um comando específico, lembre-se que a Documentação oficial está sempre disponível para consulta. Além disso, também temos um curso disponível aqui na plataforma: [Git e GitHub – Controle de Versão e Colaboração](https://hub.asimov.academy/curso/git-e-github/)

Bons estudos!

---

← [Versionamento de projetos com Git](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a07-versionamento-de-projetos-com-git.md) · [Quiz 1 — Ambiente, Bibliotecas, Erros e Versionamento com Git](../m01-modulo-1-preparando-sua-maquina-para/as14-m01-a09-quiz-1-ambiente-bibliotecas-erros-e-versionamento.md) →
