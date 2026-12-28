---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Category Application"
aula: 6
titulo: "Desabilitar o php intelephense nos testes do vscode"
duracao: "02:11"
status: transcrita
conteudo_id: 10881
video_id: "93ccc80b-dbff-430c-8727-d02ae7650656"
temas: []
---

# Desabilitar o php intelephense nos testes do vscode

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Category Application](f339-m06-category-application.md)

← [Criar mock do repositório de categoria](../m06-category-application/f339-m06-a05-criar-mock-do-repositorio-de-categoria.md) · [Aplicando na prática o pattern dto](../m06-category-application/f339-m06-a07-aplicando-na-pratica-o-pattern-dto.md) →

## Transcrição

**[00:00]** Essa aula tem uma importância bem importante, mas é porque a gente precisa corrigir isso daqui. Veja que esse método, a gente vai olhar a documentação, esse mocker que a gente criou, ele está certo. Mas o VS Code, essa extensão especificamente, a gente vê aqui, ela não consegue resolver isso daqui. Tem N formas de resolver isso, tem soluções disso pro PHPStorm, infelizmente não tem pro VS Code, pelo menos não achei nenhuma solução pra isso, pra ele conseguir fazer os mockers aqui e reconhecer. O que a gente pode fazer? Vou vir nas configurações, nessa setinha, no menu. A gente pode vir aqui em File, nas Preferências, em Séries.

**[00:46]** Aqui a gente pesquisa pelo nosso... Colocar o nome da extensão mesmo, por aqui. Vou pegar o nome da extensão, certinho. Pega aqui o nome da extensão, pra não dizer errado, volta aqui nas configurações, filtro por ela. E aqui traz todas as configurações dessa extensão. Veja que tem várias opções, uma delas eu poderia falar não dar erros, porque tem questões de erros, pra quando tentar chamar o método não existe. Acho que esse erro é útil, mas, algo que eu posso fazer é falar assim, legal, mas, aqui está a versão 8.2 PHP, no caso estou com 8.1, então não faz. Eu posso vir aqui nessa seção de Exclude, e falar assim, ignora o meu diretório ali, meus testes.

**[01:38]** Porque eu sei que está correto, então não precisa passar uma inteligência ali, não precisa fazer o link ali. Então tudo que está dentro do direto dos testes, ignora. Só isso, estou desabilitando a extensão aqui dentro. Pode fechar aqui, abrir de novo, com o CTRL SHIFT T, e voilá, a gente mockou o erro, ou seja, a gente sumiu o erro. Agora não tem mais os recursos da nossa extensão, não tem os benefícios dele mais, mas, pelo menos não tem esse erro chato, que incomoda bastante, e está funcionando, o que importa para a gente. Então é isso aí, e bora para a nossa próxima aula.

---

← [Criar mock do repositório de categoria](../m06-category-application/f339-m06-a05-criar-mock-do-repositorio-de-categoria.md) · [Aplicando na prática o pattern dto](../m06-category-application/f339-m06-a07-aplicando-na-pratica-o-pattern-dto.md) →
