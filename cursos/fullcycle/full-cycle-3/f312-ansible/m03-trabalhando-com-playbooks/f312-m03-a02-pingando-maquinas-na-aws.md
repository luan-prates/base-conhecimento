---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Trabalhando com Playbooks"
aula: 2
titulo: "Pingando máquinas na AWS"
duracao: "05:28"
status: transcrita
conteudo_id: 7377
video_id: "70235dd0-ad23-498e-a995-02a2b793b5ea"
temas: []
---

# Pingando máquinas na AWS

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Trabalhando com Playbooks](f312-m03-trabalhando-com-playbooks.md)

← [Criando máquinas na AWS](../m03-trabalhando-com-playbooks/f312-m03-a01-criando-maquinas-na-aws.md) · [Iniciando com playbooks](../m03-trabalhando-com-playbooks/f312-m03-a03-iniciando-com-playbooks.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente criou as nossas três máquinas na AWS, deixamos elas bonitonas para rodar e agora o que a gente vai fazer? Nós vamos começar a rodar o comando do Ansible localmente aqui no meu computador, mas fazendo com que essas máquinas sejam diretamente ligadas, ou seja, elas sejam disparadas, elas recebam os comandos que o Ansible está rodando aí para a gente. Maravilha? Então vamos ver como é que a gente faz isso, somente para esquentar e entender um pouco melhor sobre todo esse processo. Vamos lá então, meu povo. Seguinte, está aqui a minha máquina, deixa eu atualizar aqui, não sei se ela estava com initializing, ela está aqui agora, os dois cheques delas passaram e agora a gente vai fazer o seguinte para mexer com essas máquinas. Eu vou chegar aqui no meu VSCode, em branco aqui, vou criar o meu arquivo chamado de hosts e nesse hosts aqui eu vou fazer o seguinte, eu vou começar a colocar os IPs das máquinas que eu quero trabalhar, legal? Então eu vou chegar nessa máquina aqui ó, tá vendo? Aqui da Amazon, se você olhar, eu tenho essa máquina aqui rodando, tá vendo?

**[01:19]** Então vou copiar, vou na segunda máquina, vou copiar esse outro IP, vou na terceira máquina, aqui para mim, e vou copiar os meus três IPs agora aqui, legal? Aí a gente poderia começar, poxa vamos tentar rodar o comando do ping e etc, vamos lá. Então se eu começar aqui, vamos fazer o seguinte, o que está acontecendo agora que eu tenho esses hosts, eu tenho esses três IPs, o que vai acontecer? Será que vai funcionar ou será que não vai funcionar? Então vamos lá, eu vou rodar aqui para mim o Ansible, "-i hosts all", e depois eu vou dar "-em ping", aqui para mim, vou dar um enter e vamos aguardar aqui para a gente. Primeira coisa que ele já trouxe aqui para mim foi um permission denied, e se você perceber, alguns pontos já são claros, um permission denied que ele deu para mim é que eu estou tentando acessar como Wesley, arroba aqui, e eu não tenho nem a chave que eu quero passar, legal? Mas eu lembrei que eu tenho aquela minha key pair, e aquela minha key pair que eu baixo da Amazon, primeira coisa que eu vou ter é dar um chmod nela, para que eu possa, como se diz, dar uma permissão somente de leitura do meu usuário aqui para garantir a segurança. Então eu vou dar um chmod 400, e aqui eu vou projects, full cycle, Ansible, e aqui a minha key pair, a minha chave querida, eu acho que chama Ansible

**[03:06]** acessar aqui, legal? Maravilha, agora que eu dei permissão para essa chave, eu preciso fazer com que o Ansible use essa chave na hora de fazer o login. Então o que eu vou fazer? Aqui nesse meu arquivo de hosts, eu vou fazer uma configuração para todos os hosts aqui, então eu vou colocar all, dois pontos vars, são algumas variáveis que eu vou trabalhar, e uma variável que eu vou trabalhar é a seguinte, eu vou colocar um Ansible, underline, ssh, private key, file, é igual, e eu vou colocar o caminho dessa private key no meu computador, legal? Eu vou copiar e colar aqui, somente para não dar ruim, tá? Aqui para a gente, que é esse endereço, é esse o endereço do meu computador, até eu chegar aqui nessa minha chave, legal? Será que vai funcionar agora? Eu acho que não, mas eu quero mostrar aqui para vocês, vamos lá. Então agora eu vou rodar o mesmo comando, e pum, deu erro, e ele tá falando aqui para mim que eu tô tentando fazer o login com Wesley, né, aqui para mim, e eu não quero rodar isso com Wesley, eu quero rodar isso com Ubuntu, que é o usuário que eu preciso trabalhar no final das contas. Então agora eu vou colocar aqui um Ansible, user, e eu vou colocar que o meu Ansible user é Ubuntu, e agora, em tese, tem que funcionar, agora tem que funcionar, vamos lá, vou dar um enter, prontinho, eu consegui dar o ping pong aqui nas três máquinas que a gente subiu na WS. Então perceba,

**[04:49]** a gente está usando a chave que a WS gerou para a gente, a gente configurou ela no nosso arquivo hosts aqui, e agora com essa configuração a gente é capaz de fazer basicamente o que a gente quiser ali naquela máquina, porque nós temos o Ansible todinho configurado. Maravilha? No próximo vídeo a gente vai começar então dar andamento num outro processo, que é quando nós chamamos um camaradinha de Ansible Galaxy. Vamos ver o que é esse camarada. Grande abraço, até o nosso próximo vídeo.

---

← [Criando máquinas na AWS](../m03-trabalhando-com-playbooks/f312-m03-a01-criando-maquinas-na-aws.md) · [Iniciando com playbooks](../m03-trabalhando-com-playbooks/f312-m03-a03-iniciando-com-playbooks.md) →
