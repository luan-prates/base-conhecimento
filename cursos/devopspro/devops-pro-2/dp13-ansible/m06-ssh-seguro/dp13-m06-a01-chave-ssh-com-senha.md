---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "SSH seguro"
aula: 1
titulo: "Chave SSH com senha"
duracao: "06:07"
status: transcrita
conteudo_id: 321
video_id: "279f877b-909b-4f97-919a-301dc5127fd5"
temas: []
---

# Chave SSH com senha

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [SSH seguro](dp13-m06-ssh-seguro.md)

← [Módulo Service](../m05-ansible-module/dp13-m05-a05-modulo-service.md) · [Implementando o Ansible Ad Hoc](../m07-exemplo-pratico/dp13-m07-a01-implementando-o-ansible-ad-hoc.md) →

## Transcrição

**[00:00]** Até agora, a gente conseguiu trabalhar aqui com o Ansible, só que tem um ponto aqui que é importante e a gente não está trabalhando, que é o seguinte. Por enquanto, eu trabalhei com o Ansible utilizando chave SSH. Eu consegui definir lá o KnoHose para ele não verificar o meu arquivo KnoHose direto. Só que tem um ponto. O meu acesso não está seguro 100%. Por quê? Porque eu não estou utilizando senha. E eu não sei se você se atentou a isso, mas é importante utilizar senha na sua chave privada para poder acessar via SSH os servidores. Mas, para você utilizar senha utilizando o Ansible, tem aqui um pulo do gato que eu vou te mostrar agora. Tem uma forma que você tem que fazer para conseguir executar aqui o Ansible. Eu vou matar aqui esses servidores, para você a gente vai detonar esses caras detonar todos esses carinhas esse esse esse, esse, esse, e detonar esse carinha aqui também.

**[01:36]** Certo? E agora, o que eu vou fazer? Eu vou criar uma outra chave. ssh pgen-t rsa-b2048 e vou executar aqui. Eu no caso vou utilizar o id rsa mesmo, vou utilizar aqui o padrão e vou botar uma senha. Agora eu vou pegar essa chave, a pública, vou adicionar lá, na DigitalOcean, cadê, cadê, settings, security e vou adicionar aqui a chave, aula senha, vou adicionar aqui aí eu vou vir aqui nos droplets e vou criar quatro droplets, quatro máquinas virtuais. Beleza, vou lá, 4, vou escolher aqui aula senha, vou botar aqui dm-01-020304 e vou criar aqui os meus droplets. Ele vai criar.

**[03:05]** Enquanto isso, eu já vou mudar aqui no meu VS Code. Vou criar aqui na alteração para botar o ID RSA. Vai ser a minha chave padrão. Se não, dá ruim. Deixa eu dar um clear aqui. Vamos ver se já foi aqui, dá um refresh, vamos ver, está aqui criando a máquina, vamos esperar um pouquinho, ok, criou aqui, eu vou ver aqui agora a máquina 2. Vou colocar aqui a máquina 3. Vou colocar aqui.

**[03:52]** E a máquina 4. Vou colocar aqui. Certo? Beleza. Agora, o que acontece? Se eu executar aqui, eu vou executar agora o módulo ping. Vamos ver o que vai acontecer. Ah lá, ele pede a senha. Aí eu vou ter que ficar botando a senha em 1. Ele executa. Aí ele vai pedir a senha novamente. Ah, aqui, ele até travou. uma travada que ela entende a que acontece acontece eu botar aqui novamente em que o ping vai pedir a senha ele vai dar o resultado agora tem que botar a senha no opa no caso aqui ó se a gente dá ruim né eu tenho que botar a senha no playbook depois eu vou mostrar melhor mas ele vai pedir a senha várias vezes certo que eu vou fazer aqui eu vou agora utilizar o SSH Agent. Com o SSH Agent, eu consigo criar um agente de execução e adicionar a minha chave privada direto e executar o meu terminal sem ter que colocar a senha novamente.

**[05:17]** Então, agora, eu vou botar SSH Agent Bash, SSH Add, onde eu adiciono a minha chave, ssh id rsa, aí vai pedir a senha uma vez só, tá? E agora, olha que interessante, eu consigo executar novamente, ó, ansible all menos i, hosts menosm, ping. Só que dessa vez, ele não vai pedir a senha e vai executar ali em todos eles. Não vai dar aquele erro que deu antes. Olha lá. Executa tudo direto para mim. Certo? Então, dessa forma, eu consigo trabalhar de uma forma muito mais segura utilizando o Ansible.

---

← [Módulo Service](../m05-ansible-module/dp13-m05-a05-modulo-service.md) · [Implementando o Ansible Ad Hoc](../m07-exemplo-pratico/dp13-m07-a01-implementando-o-ansible-ad-hoc.md) →
