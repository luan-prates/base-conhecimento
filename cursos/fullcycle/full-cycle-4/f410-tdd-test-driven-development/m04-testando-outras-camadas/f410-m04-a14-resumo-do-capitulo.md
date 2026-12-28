---
tipo: material
curso: "Full Cycle 4.0"
disciplina: "TDD - Test Driven Development"
modulo: "Testando outras camadas"
aula: 14
titulo: "Resumo do capítulo"
duracao: ""
status: material
conteudo_id: 15022
video_id: ""
temas: []
---

# Resumo do capítulo

[Full Cycle 4.0](../../00-full-cycle-4.md) › [TDD - Test Driven Development](../f410-tdd-test-driven-development.md) › [Testando outras camadas](f410-m04-testando-outras-camadas.md)

← [Testando cancelamento de reserva](../m04-testando-outras-camadas/f410-m04-a13-testando-cancelamento-de-reserva.md) · [Iniciando com repositórios com banco de dados](../m05-testando-repositorio/f410-m05-a01-iniciando-com-repositorios-com-banco-de-dados.md) →

## Conteúdo

### Testando Outras Camadas com TDD: Uma Análise Aprofundada

#### Introdução: TDD Além do Domínio

O Test-Driven Development (TDD), uma prática de desenvolvimento que prioriza a criação de testes antes da implementação do código, oferece uma abordagem sólida para garantir a qualidade e a confiabilidade do software. Embora o TDD seja frequentemente associado ao teste da camada de domínio, onde as regras de negócio são definidas, sua aplicação se estende a outras camadas essenciais de uma aplicação, como a camada de aplicação (serviços) e a camada de infraestrutura (repositórios, integrações externas). O grande desafio reside em como testar essas camadas de forma eficaz, mantendo o isolamento e a clareza dos testes unitários, que são o coração do TDD. Este resumo explora técnicas e conceitos avançados para aplicar o TDD além do domínio, utilizando repositórios fakes, mocks, spies, DTOs e padrões de projeto. O objetivo é demonstrar como construir um sistema testável, independente e robusto, onde cada componente pode ser validado individualmente, facilitando a refatoração e a evolução do software.

#### Refatoração e a Segurança dos Testes: Uma Abordagem Estratégica

##### A Essência da Refatoração em TDD

A refatoração é uma prática fundamental em TDD, que consiste em melhorar a estrutura interna do código sem alterar seu comportamento externo. Em um projeto TDD, os testes automatizados atuam como uma rede de segurança durante a refatoração, permitindo que os desenvolvedores realizem mudanças com confiança. No contexto apresentado, a lógica de reembolso, inicialmente embutida em condicionais extensos, passou por uma refatoração que a tornou mais modular e fácil de manter.

##### O Padrão Strategy na Lógica de Reembolso

A refatoração da lógica de reembolso envolveu a aplicação do padrão Strategy. Esse padrão consiste em definir uma família de algoritmos, encapsulando cada um deles em classes separadas e tornando-os intercambiáveis. Cada tipo de reembolso (total, parcial e nenhum) foi encapsulado em uma classe que implementa a interface `RefundRule`. Essa abordagem promove o desacoplamento, facilitando a adição de novas regras no futuro.

Para ilustrar, o código anterior, que tratava o reembolso de forma monolítica, poderia ser similar a este:

```

// Código pré-refatoração (simplificado)
if (daysUntilCheckIn > 7) {
    this.totalPrice = 0; // reembolso total
} else if (daysUntilCheckIn >= 1) {
    this.totalPrice = this.totalPrice * 0.5; // reembolso parcial
} else {
    // sem reembolso
}
this.status = "CANCELLED";
```

Após a refatoração, a lógica de cálculo do reembolso foi delegada a uma factory, o que tornou o código mais flexível e testável:

```

// Código pós-refatoração
const refundRule = RefundRuleFactory.getRefundRule(daysUntilCheckIn);
this.totalPrice = refundRule.calculateRefund(this.totalPrice);
this.status = "CANCELLED";
```

##### A RefundRuleFactory e a Escolha Dinâmica de Algoritmos

A `RefundRuleFactory` é responsável por decidir qual estratégia de reembolso aplicar, com base nos dias até o check-in:

```

// RefundRuleFactory
export class RefundRuleFactory {
    static getRefundRule(daysUntilCheckIn: number): RefundRule {
        if (daysUntilCheckIn > 7) {
            return new FullRefund();
        } else if (daysUntilCheckIn >= 1) {
            return new PartialRefund();
        }
        return new NoRefund();
    }
}
```

##### A Interface RefundRule e o Polimorfismo

A interface `RefundRule` define o contrato que todas as classes de reembolso devem seguir:

```

// RefundRule
export interface RefundRule {
    calculateRefund(totalPrice: number): number;
}
```

Cada classe de reembolso (FullRefund, PartialRefund, NoRefund) implementa a interface `RefundRule`, permitindo o polimorfismo e a flexibilidade na aplicação das regras. Com essa refatoração, torna-se mais fácil adicionar novas regras de reembolso, com cada regra sendo testada individualmente.

#### Repositórios Fakes e Interfaces: Isolando a Persistência

##### A Necessidade de Isolamento em Testes

Ao testar camadas além do domínio, é preciso lidar com a persistência de dados. Para evitar a complexidade de um banco de dados real durante os testes unitários, utilizam-se repositórios fakes, que simulam o comportamento de um banco em memória. Esses repositórios implementam as mesmas interfaces que os repositórios reais (como `UserRepository`, `PropertyRepository` e `BookingRepository`), o que garante que a camada de aplicação não dependa de detalhes de implementação do repositório.

##### O FakeUserRepository como Exemplo

Um exemplo de repositório fake é o `FakeUserRepository`:

```

// FakeUserRepository
export class FakeUserRepository implements UserRepository {
    private users: User[] = [
        new User("1", "John Doe"),
        new User("2", "Jane Smith"),
    ];

    async findById(id: string): Promise<User | null> {
        return this.users.find(user => user.getId() === id) || null;
    }

    async save(user: User): Promise<void> {
        this.users.push(user);
    }
}
```

Este repositório armazena os dados em um array na memória e implementa os métodos `findById` e `save` da interface `UserRepository`.

##### Testando o UserService com um Repositório Fake

Ao testar o `UserService`, o `FakeUserRepository` é injetado no construtor, garantindo que o serviço dependa apenas da interface e não de uma implementação específica:

```

// Teste do UserService
describe("UserService", () => {
    let userService: UserService;
    let fakeUserRepository: FakeUserRepository;

    beforeEach(() => {
        fakeUserRepository = new FakeUserRepository();
        userService = new UserService(fakeUserRepository);
    });

    it("deve retornar null quando um ID inválido for passado", async () => {
        const user = await userService.findUserById("999");
        expect(user).toBeNull();
    });
    it("deve retornar um usuário quando um ID válido for fornecido", async () => {
        const user = await userService.findUserById("1");
        expect(user).not.toBeNull();
        expect(user?.getId()).toBe("1");
        expect(user?.getName()).toBe("John Doe");
    });

    it("deve salvar um novo usuário com sucesso usando repositorio fake e buscando novamente", async () => {
        const newUser = new User("3", "Test User");
        await fakeUserRepository.save(newUser);

        const user = await userService.findUserById("3");
        expect(user).not.toBeNull();
        expect(user?.getId()).toBe("3");
        expect(user?.getName()).toBe("Test User");
    });
});
```

A interface `UserRepository` garante o desacoplamento, permitindo que o serviço seja testado com qualquer implementação de repositório que siga o contrato definido pela interface.

#### DTOs: Organizando Dados de Entrada

##### A Importância dos DTOs

Para organizar a entrada de dados, é fundamental utilizar DTOs (Data Transfer Objects). Um DTO é um objeto que carrega dados entre camadas da aplicação. O `CreateBookingDTO` agrupa os dados necessários para criar uma reserva, tais como:

```

// CreateBookingDTO
export interface CreateBookingDTO {
    propertyId: string;
    guestId: string;
    startDate: Date;
    endDate: Date;
    guestCount: number;
}
```

Utilizando DTOs, o código se torna mais claro e testável, evitando parâmetros soltos e garantindo que todos os dados necessários sejam passados de forma estruturada. Além disso, DTOs específicos podem ser criados para cada operação, evitando sobrecarga de um mesmo objeto.

#### Mocks: Isolando Dependências com Simulações

##### O Propósito dos Mocks em Testes Unitários

Ao testar o `BookingService`, que depende do `PropertyService` e `UserService`, é necessário isolar o serviço a ser testado das suas dependências. Isso é feito utilizando mocks, que são objetos que simulam o comportamento das dependências, permitindo controlar o retorno dos seus métodos e simulando diversos cenários.

##### Utilizando jest.mock para Criar Mocks

O Jest, um framework de testes popular, oferece a função `jest.mock` para criar mocks:

```

// Mocks no teste do BookingService
jest.mock("./property_service");
jest.mock("./user_service");
```

Com `jest.mock`, o Jest substitui a implementação real do `PropertyService` e do `UserService` por mocks.

##### Controlando o Comportamento dos Mocks com mockResolvedValue

Após criar os mocks, é preciso definir o comportamento dos seus métodos utilizando `mockResolvedValue`, que permite definir o valor que será retornado pelos métodos:

```

// Simulando retornos dos mocks
mockPropertyService.findPropertyById.mockResolvedValue(mockProperty);
mockUserService.findUserById.mockResolvedValue(mockUser);
```

Neste exemplo, `mockPropertyService.findPropertyById` retornará o objeto `mockProperty` e `mockUserService.findUserById` retornará o objeto `mockUser`.

##### Exemplos de MockProperty e MockUser

Os objetos `mockProperty` e `mockUser` são objetos de simulação, que definem quais valores serão retornados pelos seus métodos. Por exemplo:

```

// Exemplo de mockProperty
const mockProperty = {
    getId: jest.fn().mockReturnValue("1"),
    isAvailable: jest.fn().mockReturnValue(true),
    validateGuestCount: jest.fn(),
    calculateTotalPrice: jest.fn().mockReturnValue(500),
    addBooking: jest.fn(),
} as any;

// Exemplo de mockUser
const mockUser = {
    getId: jest.fn().mockReturnValue("1"),
} as any;
```

Esses objetos simulam o comportamento dos objetos reais, permitindo que os testes sejam executados sem depender de implementações concretas.

#### Spies: Monitorando Interações Internas

##### Utilizando jest.spyOn para Criar Spies

Para verificar se métodos específicos são chamados, e com quais parâmetros, utilizam-se spies, que são uma forma de monitorar a execução de métodos. O Jest oferece a função `jest.spyOn` para criar spies:

```

// Exemplo de spy
const spyFindById = jest.spyOn(fakeBookingRepository, "findById");

// ... código para cancelar a reserva

expect(spyFindById).toHaveBeenCalledWith(booking.getId());
expect(spyFindById).toHaveBeenCalledTimes(2);
spyFindById.mockRestore();
```

`jest.spyOn` recebe como argumento o objeto onde o método será espiado e o nome do método. O objeto `spyFindById` pode ser utilizado para verificar se o método foi chamado, quantas vezes foi chamado e com quais argumentos.

##### Verificando Chamadas com toHaveBeenCalledWith e toHaveBeenCalledTimes

O método `toHaveBeenCalledWith` garante que o método foi chamado com os parâmetros esperados e o método `toHaveBeenCalledTimes` garante que o método foi chamado o número esperado de vezes. Após o teste, é importante chamar o método `mockRestore()` para remover o spy e restaurar o comportamento original do método.

#### Testando o `BookingService`: Cenários de Sucesso e Falha

##### Testando a Criação de Reservas

No teste da criação de reservas, o `BookingService` é testado com mocks para simular cenários diversos, garantindo que ele:

1. Busque a propriedade e o usuário corretamente.
2. Valide os dados de entrada.
3. Crie o objeto `Booking`.
4. Salve a reserva no repositório.

Um teste de sucesso é apresentado:

```

// Teste do BookingService para criação de reserva
it("deve criar uma reserva com sucesso usando respositorio fake", async () => {
    mockPropertyService.findPropertyById.mockResolvedValue(mockProperty);
    mockUserService.findUserById.mockResolvedValue(mockUser);

    const bookingDTO: CreateBookingDTO = {
        propertyId: "1",
        guestId: "1",
        startDate: new Date("2024-12-20"),
        endDate: new Date("2024-12-25"),
        guestCount: 2,
    };

    const result = await bookingService.createBooking(bookingDTO);

    expect(result).toBeInstanceOf(Booking);
    expect(result.getStatus()).toBe("CONFIRMED");
    expect(result.getTotalPrice()).toBe(500);

    const savedBooking = await fakeBookingRepository.findById(result.getId());
    expect(savedBooking).not.toBeNull();
    expect(savedBooking?.getId()).toBe(result.getId());
});
```

Este teste verifica o fluxo completo da criação de reservas, desde a busca dos dados até a persistência no repositório.

##### Testando Exceções no BookingService

É crucial testar os cenários de erro, como quando a propriedade não é encontrada ou quando o usuário não existe. Para isso, é necessário usar os mocks para simular esses casos:

```

// Teste para propriedade não encontrada
it("deve lançar um erro quando a propriedade não for encontrada", async () => {
    mockPropertyService.findPropertyById.mockResolvedValue(null);

    const bookingDTO: CreateBookingDTO = {
        propertyId: "1",
        guestId: "1",
        startDate: new Date("2024-12-20"),
        endDate: new Date("2024-12-25"),
        guestCount: 2,
    };

    await expect(bookingService.createBooking(bookingDTO)).rejects.toThrow(
        "Properiade não encontrada."
    );
});

// Teste para usuário não encontrado
it("deve lançar um erro quando o usuário não for encontrado", async () => {
    const mockProperty = {
        getId: jest.fn().mockReturnValue("1"),
    } as any;

    mockPropertyService.findPropertyById.mockResolvedValue(mockProperty);
    mockUserService.findUserById.mockResolvedValue(null);

    const bookingDTO: CreateBookingDTO = {
        propertyId: "1",
        guestId: "1",
        startDate: new Date("2024-12-20"),
        endDate: new Date("2024-12-25"),
        guestCount: 2,
    };

    await expect(bookingService.createBooking(bookingDTO)).rejects.toThrow(
        "Usuário não encontrado."
    );
});
```

Ao simular essas exceções, os testes garantem que o `BookingService` lide com esses casos de forma adequada.

#### Cancelamento de Reservas: Integrando Regras de Reembolso e Domínio

##### Testando o Cancelamento de Reservas

O cancelamento de reservas envolve regras complexas, como o cálculo do reembolso e a alteração do status da reserva. O teste do `BookingService` verifica se a orquestração ocorre corretamente, garantindo a integração entre a factory de reembolso e o domínio.

##### Exemplo de Teste de Cancelamento de Reservas

Um exemplo do teste do cancelamento:

```

// Teste de cancelamento de reserva
it("deve cancelar uma reserva existente usando o repositório fake", async () => {
    const mockProperty = {
        getId: jest.fn().mockReturnValue("1"),
        isAvailable: jest.fn().mockReturnValue(true),
        validateGuestCount: jest.fn(),
        calculateTotalPrice: jest.fn().mockReturnValue(500),
        addBooking: jest.fn(),
    } as any;

    const mockUser = {
        getId: jest.fn().mockReturnValue("1"),
    } as any;

    mockPropertyService.findPropertyById.mockResolvedValue(mockProperty);
    mockUserService.findUserById.mockResolvedValue(mockUser);

    const bookingDTO: CreateBookingDTO = {
        propertyId: "1",
        guestId: "1",
        startDate: new Date("2024-12-20"),
        endDate: new Date("2024-12-25"),
        guestCount: 2,
    };

    const booking = await bookingService.createBooking(bookingDTO);

    const spyFindById = jest.spyOn(fakeBookingRepository, "findById");

    await bookingService.cancelBooking(booking.getId());

    const canceledBooking = await fakeBookingRepository.findById(
        booking.getId()
    );

    expect(canceledBooking?.getStatus()).toBe("CANCELLED");
    expect(spyFindById).toHaveBeenCalledWith(booking.getId());
    expect(spyFindById).toHaveBeenCalledTimes(2);
    spyFindById.mockRestore();
});
```

Este teste verifica o fluxo completo do cancelamento de reservas, desde a busca do booking no repositório até a alteração do status para "CANCELLED".

#### Testando Cenários Complexos: Reserva Sobreposta

##### Simulação de Reserva Sobreposta

Para garantir que a aplicação lide corretamente com tentativas de reservas sobrepostas, um teste é criado para simular essa situação. O teste força o mock do `Property` a retornar que a propriedade não está mais disponível, e verifica se o `BookingService` lança a exceção esperada:

```

it("deve lançar um erro ao tentar criar reserva para um período já reservado", async () => {
    const mockProperty = {
        getId: jest.fn().mockReturnValue("1"),
        isAvailable: jest.fn().mockReturnValue(true),
        validateGuestCount: jest.fn(),
        calculateTotalPrice: jest.fn().mockReturnValue(500),
        addBooking: jest.fn(),
    } as any;

    const mockUser = {
        getId: jest.fn().mockReturnValue("1"),
    } as any;

    mockPropertyService.findPropertyById.mockResolvedValue(mockProperty);
    mockUserService.findUserById.mockResolvedValue(mockUser);

    const bookingDTO: CreateBookingDTO = {
        propertyId: "1",
        guestId: "1",
        startDate: new Date("2024-12-20"),
        endDate: new Date("2024-12-25"),
        guestCount: 2,
    };

    const result = await bookingService.createBooking(bookingDTO);

    mockProperty.isAvailable.mockReturnValue(false);
    mockProperty.addBooking.mockImplementationOnce(() => {
        throw new Error(
            "A propriedade não está disponível para o período selecionado."
        );
    });

    await expect(bookingService.createBooking(bookingDTO)).rejects.toThrow(
        "A propriedade não está disponível para o período selecionado."
    );
});
```

Este teste assegura que o `BookingService` não permite a criação de reservas em períodos já reservados.

#### A Importância dos Nomes Expressivos nos Testes

Os testes na camada de aplicação utilizam descrições claras e concisas, atuando como documentação viva do sistema. Os nomes dos testes, como "deve criar uma reserva com sucesso", "deve lançar um erro quando o usuário não for encontrado" e "deve cancelar uma reserva existente usando o repositório fake", são autoexplicativos, facilitando a compreensão do código por outros desenvolvedores.

---

← [Testando cancelamento de reserva](../m04-testando-outras-camadas/f410-m04-a13-testando-cancelamento-de-reserva.md) · [Iniciando com repositórios com banco de dados](../m05-testando-repositorio/f410-m05-a01-iniciando-com-repositorios-com-banco-de-dados.md) →
