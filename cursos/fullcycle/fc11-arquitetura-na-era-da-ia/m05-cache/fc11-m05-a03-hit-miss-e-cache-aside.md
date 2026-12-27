---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Cache"
aula: 3
titulo: "Hit, miss e cache-aside"
duracao: "04:06"
status: transcrita
conteudo_id: 18337
video_id: "6d1ec3c6-4c18-467f-a4bd-ca175b8df70e"
temas: []
---

# Hit, miss e cache-aside

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Cache](fc11-m05-cache.md)

← [Cache em aplicações com IA não é só performance](../m05-cache/fc11-m05-a02-cache-em-aplicacoes-com-ia-nao-e-so-performance.md) · [TTL, resposta stale e invalidação](../m05-cache/fc11-m05-a04-ttl-resposta-stale-e-invalidacao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente começou a organizar a ideia de cache em aplicações com o IA. A gente viu que o ponto, ele não é simplesmente deixar a aplicação mais rápida, mas entender quando que uma chamada para um modelo realmente precisa acontecer de novo. Agora, a gente vai para a primeira peça prática desse raciocínio, que é o hit, miss e o padrão cache aside. E eu não quero transformar isso aqui numa aula básica de cache, porque provavelmente você já possa ter uma ideia geral sobre isso, dependendo de quanto tempo você trabalha aí na área. Mas vale alinhar o conceito dentro do fluxo com o IA, porque aqui o impacto é um pouco diferente. Quando uma aplicação recebe uma requisição, ela pode procurar primeiro se já existe uma resposta aproveitável no cache.

**[00:51]** Se existe, nós temos um cache hit. A aplicação retorna a resposta e não chama o modelo. Isso aí é importante. O ganho não é só em alguns milissegundos a menos. A gente evitou tokens, evitou latência de inferência, a gente evitou dependência do provedor naquele momento e reduziu uma chamada externa. Agora, se a resposta não existe no cache, temos um cache miss. Aí a aplicação segue o fluxo normal, chama o modelo. Recebe a resposta, valida o resultado e se fizer sentido, salva aquela resposta no cache para uma próxima vez. Esse desenho é o que normalmente chamamos de cache aside. A aplicação olha para o cache, se encontrou, usa. Se não encontrou, busca na fonte original e daí a gente grava no cache.

**[01:44]** Trazendo para o nosso exemplo de analisador de tickets, o fluxo ficaria mais ou menos assim. O usuário envia uma mensagem. Antes de chamar IA, a aplicação gera uma chave de cache para aquela entrada. Se encontrar uma resposta válida, retorna. Se não encontrar, chama o modelo, recebe a classificação do ticket, salva o resultado e devolve para o usuário. Aparentemente é simples, só que aqui começa a parte arquitetural. Em uma aplicação com IA, o cache hit pode não ser apenas achei alguma coisa com o mesmo texto, uma resposta que ainda faz sentido para esse fluxo. Por isso, mesmo antes de falar de fingerprint com mais detalhes, a gente já precisa ter essa preocupação na cabeça.

**[02:34]** O cache hit precisa ser confiável. Se ele não for confiável, ele vira uma otimização, vamos dizer assim, muito perigosa. E o miss também não é só a ausência de dado. Às vezes o dado existe, mas ele não deve ser usado. Talvez o prompt mudou, talvez a regra mudou, a resposta anterior, sei lá, ela tenha vindo ali com um nível de confiança baixo, talvez aquele tipo de análise não possa mais ser utilizado. Então, na prática, a aplicação pode tratar isso como um miss, mesmo tendo algo armazenado. E esse ponto é importante porque muita gente Pense em cache apenas como armazenamento, mas em sistemas como o IA, cache também é uma decisão.

**[03:21]** A aplicação precisa decidir se aquela resposta pode ser reutilizada ou se é melhor chamar o modelo novamente. Então, nesse primeiro momento, a gente tem que pensar na seguinte estrutura básica. No hit, eu evito a chamada para IA. No miss, eu chamo a IA e posso salvar o resultado. E no cache aside, quem controla esse fluxo é a própria aplicação. Aí no próximo vídeo, a gente vai completar essa base falando sobre TTL. Respostas, stale e invalidação. Porque encontrar algo no cache é só uma parte da história. A outra parte é saber por quanto tempo aquilo ainda vai continuar confiável.

---

← [Cache em aplicações com IA não é só performance](../m05-cache/fc11-m05-a02-cache-em-aplicacoes-com-ia-nao-e-so-performance.md) · [TTL, resposta stale e invalidação](../m05-cache/fc11-m05-a04-ttl-resposta-stale-e-invalidacao.md) →
