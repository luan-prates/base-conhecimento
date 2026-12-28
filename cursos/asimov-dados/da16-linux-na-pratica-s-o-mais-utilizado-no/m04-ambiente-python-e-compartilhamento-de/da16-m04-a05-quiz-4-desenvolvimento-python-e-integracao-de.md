---
tipo: material
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Ambiente Python e Compartilhamento de Arquivos"
aula: 5
titulo: "Quiz 4 – Desenvolvimento Python e Integração de Máquinas Virtuais"
duracao: ""
status: material
conteudo_id: 85162
video_id: ""
temas: []
---

# Quiz 4 – Desenvolvimento Python e Integração de Máquinas Virtuais

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Ambiente Python e Compartilhamento de Arquivos](da16-m04-ambiente-python-e-compartilhamento-de.md)

← [Utilizando Adicionais de Convidado do VirtualBox](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a04-utilizando-adicionais-de-convidado-do-virtualbox.md) · [Teste Final: Linux na Prática](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a06-teste-final-linux-na-pratica.md) →

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Sobre os Adicionais de Convidado (Guest Additions) do VirtualBox, analise as afirmações abaixo e identifique a alternativa que contém apenas as afirmações verdadeiras: I. São um conjunto de módulos e drivers instalados no sistema convidado para melhorar a integração com a máquina física. II. Após a instalação, permitem funcionalidades como o redimensionamento automático da tela e a movimentação livre do mouse entre o host e a VM. III. A instalação exige que o sistema operacional da máquina virtual seja reiniciado para aplicar as alterações e carregar os módulos. IV. Eles permitem que a máquina virtual acesse o hardware gráfico da máquina física sem precisar de um sistema operacional.**

- I, II e III estão corretas.
- II, III e IV estão corretas.
- I, II e IV estão corretas.
- Todas as afirmações estão corretas.

**2. Qual a principal diferença conceitual entre a instalação inicial do VSCode via pacote .deb e o processo de atualização desse software em uma distribuição Linux como o Lubuntu?**

- O pacote .deb é utilizado para instalar o VSCode em máquinas físicas, enquanto máquinas virtuais só permitem a instalação via terminal.
- O pacote .deb serve apenas para a instalação manual única, enquanto as atualizações futuras são integradas ao sistema através da adição automática de um repositório oficial da Microsoft durante a instalação.
- A instalação manual via .deb é obrigatória a cada nova versão, pois o Linux não permite repositórios de terceiros para editores de código.
- O pacote .deb instala apenas a interface gráfica, enquanto o comando apt upgrade é necessário para instalar as funcionalidades de programação.

**3. No Lubuntu, para preparar um ambiente de desenvolvimento Python que permita a criação de ambientes virtuais isolados para gerenciar as dependências de diferentes projetos, quais pacotes devem ser instalados via gerenciador de pacotes apt?**

- pip e virtualbox
- python3 e vscode
- python3 e python3-venv
- python-dev e micro

**4. Ao configurar uma Pasta Compartilhada entre o Windows (Hospedeiro) e o Lubuntu (Convidado), um usuário executou o seguinte comando no terminal da máquina virtual: sudo usermod -aG vboxsf daniel Considerando que “daniel” é o nome do usuário no sistema Linux, qual é a finalidade prática dessa análise de código?**

- Criar um link simbólico da pasta compartilhada dentro do diretório /bin.
- Adicionar o usuário ao grupo necessário para ter permissão de acesso e leitura aos arquivos da pasta compartilhada.
- Alterar a senha do usuário daniel para que ele possa montar discos externos.
- Instalar os drivers de rede para que a pasta seja compartilhada via internet.

**5. Para definir o editor Micro como o editor padrão do sistema no terminal do Lubuntu, utiliza-se o comando ______ seguido da seleção do número correspondente ao editor desejado na lista apresentada. Para salvar um arquivo editado dentro do Micro, o atalho de teclado utilizado é ____ __.**

- code . | Ctrl + C
- sudo update-alternatives –config editor | Ctrl + S
- sudo apt update | Ctrl + Q
- sudo micro –default | Ctrl + Z

---

← [Utilizando Adicionais de Convidado do VirtualBox](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a04-utilizando-adicionais-de-convidado-do-virtualbox.md) · [Teste Final: Linux na Prática](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a06-teste-final-linux-na-pratica.md) →
