---
tipo: material
curso: "Analista de Dados"
disciplina: "Linux na Prática: S.O. mais Utilizado no Mercado"
modulo: "Ambiente Python e Compartilhamento de Arquivos"
aula: 6
titulo: "Teste Final: Linux na Prática"
duracao: ""
status: material
conteudo_id: 85163
video_id: ""
temas: []
---

# Teste Final: Linux na Prática

[Analista de Dados](../../00-analista-de-dados.md) › [Linux na Prática: S.O. mais Utilizado no Mercado](../da16-linux-na-pratica-s-o-mais-utilizado-no.md) › [Ambiente Python e Compartilhamento de Arquivos](da16-m04-ambiente-python-e-compartilhamento-de.md)

← [Quiz 4 – Desenvolvimento Python e Integração de Máquinas Virtuais](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a05-quiz-4-desenvolvimento-python-e-integracao-de.md)

## Conteúdo do material

Questionário da plataforma: só perguntas e alternativas, sem gabarito.

**1. Diferentes distribuições Linux seguem filosofias e ciclos de lançamento distintos. Ao comparar o Arch Linux com o Ubuntu, qual característica define melhor o modelo de atualização do Arch Linux?**

- Foco exclusivo em estabilidade para servidores corporativos, evitando atualizações frequentes.
- Dependência de pacotes .deb e do gerenciador de pacotes APT para todas as atualizações.
- Lançamentos regulares a cada seis meses com versões LTS a cada dois anos.
- Modelo de lançamento contínuo (rolling release), garantindo sempre as versões mais recentes dos softwares sem precisar reinstalar o sistema.

**2. Analise o seguinte comando encadeado e identifique qual será o resultado final exibido no terminal: ps aux | grep -i "python" | wc -l**

- O encerramento imediato de todos os processos relacionados ao Python.
- O número total de linhas (processos) que contêm a palavra “python” na lista de processos ativos.
- O conteúdo de todos os scripts Python salvos no disco rígido.
- A lista de todos os usuários que têm permissão para executar o Python.

**3. Em 1992, Linus Torvalds tomou uma decisão crucial para o crescimento do Linux ao relicenciar o núcleo sob a licença GNU General Public License (GPL). Qual foi a principal consequência jurídica e prática dessa mudança para o projeto?**

- Criou uma obrigatoriedade de pagamento de royalties para cada nova distribuição lançada.
- Proibiu a distribuição comercial do sistema, tornando-o exclusivo para universidades.
- O Linux passou a ser um software proprietário controlado pela Microsoft.
- Permitiu que qualquer pessoa pudesse usar, modificar e distribuir o software livremente, desde que mantivesse os mesmos termos de licenciamento.

**4. Complete as lacunas com os atalhos de teclado corretos do gerenciador de arquivos PCManFM-Qt: Para abrir o terminal diretamente na pasta atual, utiliza-se a tecla __ . Já para exibir ou ocultar os arquivos que começam com um ponto (arquivos ocultos), utiliza-se a combinação __.**

- F4 | Ctrl + H
- F3 | Shift + Delete
- F2 | Ctrl + T
- F10 | Ctrl + Alt + T

**5. Um arquivo de configuração importante do sistema apresenta as permissões representadas pela notação simbólica -rw-r--r--. Como essas mesmas permissões seriam representadas utilizando a notação numérica (octal)?**

- 777
- 600
- 644
- 755

**6. Sobre a criação e remoção de estruturas no Linux via linha de comando, avalie quais das afirmações abaixo são verdadeiras: I. O comando mkdir -p A/B/C permite criar uma estrutura de pastas aninhadas de uma só vez. II. O comando rmdir pode ser usado para remover qualquer diretório, mesmo que contenha arquivos importantes. III. A opção -rf no comando rm força a remoção de diretórios e seu conteúdo de forma irreversível. IV. O comando touch é usado exclusivamente para deletar arquivos vazios do sistema.**

- Apenas I e II são verdadeiras.
- Todas são verdadeiras.
- Apenas II e IV são verdadeiras.
- Apenas I e III são verdadeiras.

**7. Após a instalação dos Adicionais de Convidado no VirtualBox, um usuário deseja verificar via terminal se os módulos do kernel foram carregados corretamente. Qual comando deve ser utilizado e qual grupo o usuário deve integrar para acessar pastas compartilhadas com o hospedeiro?**

- man guest-additions | grupo daniel
- top | grupo root
- ls -la | grupo sudo
- lsmod | grep vboxguest | grupo vboxsf

**8. Para configurar um ambiente de desenvolvimento Python moderno no Lubuntu, o aluno deve realizar alguns passos. Preencha as lacunas corretamente: Primeiro, instala-se o suporte a ambientes virtuais com o pacote ____. Depois, ao instalar o VSCode via pacote .deb, o sistema configura automaticamente um ____ para que as atualizações futuras ocorram via apt upgrade.**

- build-essential | kernel do sistema
- python3-pip | link simbólico
- python3-venv | repositório oficial
- micro | atalho na área de trabalho

**9. O arquivo /etc/passwd é fundamental para a identificação de usuários no Linux. Ao analisar uma linha deste arquivo, como o administrador pode identificar, através do campo UID, que se trata da conta do superusuário (root)?**

- O UID para o superusuário é sempre 0.
- O UID deve ser obrigatoriamente 1000.
- O UID é o nome do diretório pessoal, como /root.
- O UID é representado pelo caractere “x”.

**10. Analise o seguinte cenário de navegação no terminal: o usuário “daniel” está no diretório /home/daniel/Documentos e deseja mover-se para a pasta de arquivos temporários do sistema, localizada na raiz. Qual comando representa o uso de um caminho absoluto para realizar essa tarefa?**

- cd ~/tmp
- cd ..
- cd /tmp
- cd tmp

---

← [Quiz 4 – Desenvolvimento Python e Integração de Máquinas Virtuais](../m04-ambiente-python-e-compartilhamento-de/da16-m04-a05-quiz-4-desenvolvimento-python-e-integracao-de.md)
