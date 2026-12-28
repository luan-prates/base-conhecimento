---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 9
titulo: "Extras Hosts"
duracao: "02:32"
status: transcrita
conteudo_id: 14652
video_id: "4522bb3a-4710-4be3-9020-9ad621463362"
temas: []
---

# Extras Hosts

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Networks](../m09-compose/f402-m09-a08-networks.md) · [Compose Watch](../m09-compose/f402-m09-a10-compose-watch.md) →

## Transcrição revisada pela plataforma

Agora que entendemos melhor toda essa questão de rede com o Docker, o que faremos? Lembra quando falamos dos hosts adicionais, que podemos dar um add host? No nosso caso, utilizávamos esse host para que o container conseguisse acessar a máquina host. Basicamente, isso modificava o comportamento do arquivo /etc/hosts, que é alterado na construção do container, possibilitando que ele obtenha o IP da máquina host para essa comunicação.

No Docker Compose, também é possível fazer isso por meio de um parâmetro chamado extra hosts. Assim, adiciono o extra hosts e, nele, posso definir, por exemplo, host.docker.internal host gateway. Dessa forma, reproduzo essa configuração, que, de maneira geral, não é um problema, mas sim algo necessário conforme a demanda.

Em seguida, executo "docker compose app-d" para subir novamente a aplicação Node com essa opção e verifico no /etc/hosts se ela foi configurada corretamente. Executo "node app", depois "cat /etc/hosts" e, ao visualizar, identifico "docker.host.docker.internal", demonstrando que essa mudança no Docker Compose está funcionando.

Vale ressaltar que o parâmetro extra hosts não precisa ser utilizado apenas para host.docker.internal; pode-se definir qualquer outro host para redirecionamento. Por exemplo, se quisermos que, toda vez que alguém dentro do container acesse google.com, seja redirecionado para o localhost do container, basta definir google.com como host e manter o IP desejado. Dessa forma, temos mais uma opção que pode ser utilizada no Docker Compose.

## Transcrição

**[00:00]** Bom pessoal, agora que a gente entendeu melhor toda essa pegada aqui de rede com o Docker, o que a gente vai fazer? Lembra quando a gente falou dos hosts adicionais, que a gente pode dar um add host? E no nosso caso, a gente utilizava esse host para fazer com que o container conseguisse acessar a nossa máquina host aqui, né? Então, basicamente isso mudava o comportamento do etc barra hosts, né? Aquele arquivinho que acaba sendo alterado na construção do container, né? Onde ele consegue ter o IP da máquina host para conseguir fazer essa comunicação. No Docker Compose, a gente também consegue fazer isso tá basicamente é um outro parâmetro aqui chamado de extra hosts tá então eu vou colocar aqui ó extra hosts tá e nesse extra hosts eu posso colocar exatamente daquela forma host.docker.internal host gateway e daí eu já tenho novamente esse problema e de forma já tenho novamente esse problema que de forma geral não é um problema, né?

**[01:07]** É algo que a gente precisa, dependendo de uma necessidade, a gente pode conseguir rodar, né? Então eu vou dar um docker compose app-d vou subir novamente a minha aplicação Node com essa opção e a gente dá uma olhada lá no nosso etc hosts pra ver se ele foi colocado certinho, tá? Então vamos lá eu vou dar um exec aqui, node app, daí eu vou dar um cat barra etc, barra hosts e aqui se a gente vê, ó docker. host.docker.internal então a gente viu que essa mudança aqui também no docker Docker Compose, ele faz e ele consegue nos ajudar nesse tipo de sentido. E lembrando, esse tipo de extra hosts, a gente não precisa fazer isso necessariamente para o host.docker.interno.

**[01:57]** Eu posso colocar qualquer outro tipo de host para eu fazer o redirecionamento. Por exemplo, vamos imaginar que eu quero fazer que toda vez que alguém dentro do container acesse google.com, ele seja redirecionado para localhost do container. Então, basta, nesse caso aqui, eu colocar o google.com como host e mantendo o IP para onde você quer trazer, por exemplo. Então, está aqui mais uma opção que você consegue utilizar no Docker Compose.

---

← [Networks](../m09-compose/f402-m09-a08-networks.md) · [Compose Watch](../m09-compose/f402-m09-a10-compose-watch.md) →
