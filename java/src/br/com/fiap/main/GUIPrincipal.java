package br.com.fiap.main;

import br.com.fiap.bean.*;

import java.awt.*;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.*;

@SuppressWarnings("serial")
public class GUIPrincipal extends JFrame{
    //atributos que usam as classes criadas, melhor jeito que encontrei de usar as classes com GUI.
    //já sã declarados valores para facilitar testes do projeto, mas podem ser modificados pelo usuário depois
    private Missao missao = new Missao("Mars Colony", "Marte", 1500);
    private Relatorio relatorio = new Relatorio();
    private ModuloEstacao moduloA = new ModuloEstacao("Cabine de controle", "Comanda a operação");
    private ModuloEstacao moduloB = new ModuloEstacao("Plantações", "Mantém as plantações da equipe");
    private ModuloEstacao moduloC = new ModuloEstacao("Laboratório", "Máquinas, processos químicos e estudos");
    private Sensor sensorCorporal1 = new Sensor();
    private Sensor sensorCorporal2 = new Sensor();
    private Sensor sensorCorporal3 = new Sensor();
    private Sensor sensorCorporal4 = new Sensor();
    private Tripulante tripulante1 = new Tripulante("Sophia Nakamura", "13", "Comandante",
            sensorCorporal1, moduloA);
    private Tripulante tripulante2 = new Tripulante("Murilo Souza", "14", "Engenheiro de sistemas",
            sensorCorporal2, moduloC);
    private Tripulante tripulante3 = new Tripulante("Carlos Franco", "22", "Engenheiro de robótica",
            sensorCorporal3, moduloC);
    private Tripulante tripulante4 = new Tripulante("Henrique Bonachela", "67", "Engenheiro Agronomo",
            sensorCorporal4, moduloB);
    private Alerta alertaPersonalizado;
    //módulos JFrame
    private Container contentPane;
    private JMenuBar mnBarra;
    private JMenu mnSistema, mnTripulante, mnMissao, mnRelatorio;
    private JMenuItem miSair, miRecadastrarDados, miAjuda, miVisualizarTripulante, miVisualizarMissao, miVisualizarModulos, miEditarModulos, miAnalisarTripulante, miRandomizarSensores, miVisualizarAlertas, miVisualizarRelatorio, miAlertaPersonalizado, miReiniciarRelatorio;
    private ImageIcon logoAura;
    private JLabel lbImagem;

    public GUIPrincipal(){
        inicializarComponentes();
        definirEventos();
    }
    private void inicializarComponentes(){
        setTitle("Aura - Dashboard");
        setBounds(0,0,600,400);
        contentPane = getContentPane();
        contentPane.setBackground(Color.black);
        //Configurações da logo
        logoAura = new ImageIcon(getClass().getResource("images/logo-aura.png"));
        lbImagem = new JLabel(logoAura);
        add(lbImagem);
        lbImagem.setBounds(0,0,600,400);
        //menu
        mnBarra = new JMenuBar();
        mnSistema = new JMenu("Sistema");
        mnSistema.setMnemonic('S');
        mnMissao = new JMenu("Missão");
        mnMissao.setMnemonic('M');
        mnTripulante = new JMenu("Tripulantes");
        mnTripulante.setMnemonic('T');
        mnRelatorio = new JMenu("Relatório");
        mnRelatorio.setMnemonic('R');
        miSair = new JMenuItem("Sair");
        //Permite o usuário mudar os dados que eu já declarei
        miRecadastrarDados = new JMenuItem("Editar dados");
        //Item com todas as funções da janela
        miAjuda = new JMenuItem("Ajuda");
        //Executa a análise de tripulantes
        miAnalisarTripulante = new JMenuItem("Analisar tripulante");
        //mostra Tripualnte.detalhesTripulante de cada objeto Tripulante
        miVisualizarTripulante = new JMenuItem("Ver tripulantes");
        //Isso ajuda a testar as funcionalidades, mudando valores do sensor de cada tripulantes para aleatórios
        miRandomizarSensores = new JMenuItem("Teste de sensores");
        //mostra Missao.detalhesMissao
        miVisualizarMissao = new JMenuItem("Detalhes");
        //mostra moduloEstacao.detalhesModuloEstacao de cada objeto ModuloEstacao
        miVisualizarModulos = new JMenuItem("Ver módulos");
        //Permite alterar iluminação e temperatura de algum módulo
        miEditarModulos = new JMenuItem("Editar módulos");
        //Mostra os aleras concatenados no atribuo alertas do relatorio
        miVisualizarAlertas = new JMenuItem("Ver alertas");
        //mostra o relatório (Relatorio.detalhesRelatorio)
        miVisualizarRelatorio = new JMenuItem("Ver relatório");
        //cria um alerta personalizado, usando o metodo gerarAlerta (sobrecarga)
        miAlertaPersonalizado = new JMenuItem("Alerta personalizado");
        //Instancia o relatório novamente, zerando os atributos e colocando a data atual como a data do relatório
        miReiniciarRelatorio = new JMenuItem("Resetar relatório");

        setJMenuBar(mnBarra);
        mnBarra.add(mnSistema);
        mnBarra.add(mnMissao);
        mnBarra.add(mnTripulante);
        mnBarra.add(mnRelatorio);
        mnSistema.add(miSair);
        mnSistema.add(miRecadastrarDados);
        mnSistema.add(miAjuda);
        mnTripulante.add(miAnalisarTripulante);
        mnTripulante.add(miVisualizarTripulante);
        mnTripulante.add(miRandomizarSensores);
        mnMissao.add(miVisualizarMissao);
        mnMissao.add(miVisualizarModulos);
        mnMissao.add(miEditarModulos);
        mnRelatorio.add(miVisualizarAlertas);
        mnRelatorio.add(miAlertaPersonalizado);
        mnRelatorio.add(miVisualizarRelatorio);
        mnRelatorio.add(miReiniciarRelatorio);
    }
    private void definirEventos(){
        miSair.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                System.exit(0);
            }
        });
        miRecadastrarDados.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                //O e parece ser uma variavel e como o acima declarou como e action já pegou esse nome
                int opcao = 10; //não da do-while porque opcao recebe valor apenas dentro de try
                //menus
                while (opcao != 0) {
                    try {
                        opcao = Integer.parseInt(JOptionPane.showInputDialog("Escolha uma opção para alterar os dados:\n1. Missão\n2. Módulos\n3. Tripulantes\n0. Sair de recadastro"));
                        int opcao2 = 10; //Dessa vez criei uma opção 2 para evitar confusão
                        // Ela vai ser usada em cada switch dentro do switch principal
                        switch (opcao){
                            case 1:
                                //mostra valores atuais
                                JOptionPane.showMessageDialog(null, missao.detalhesMissao(), "Valores atuais:", JOptionPane.INFORMATION_MESSAGE);
                                while (opcao2 != 0) {
                                    try {
                                        opcao2 = Integer.parseInt(JOptionPane.showInputDialog("Digite o dado da missão que você quer alterar:\n1. Nome\n2. Destino\n3. Duração\n0. Não desejo alterar dados da missão"));
                                        switch (opcao2) {
                                            case 1:
                                                String novoNome = JOptionPane.showInputDialog("Qual será o novo nome?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar o nome \"%s\" por \"%s\"?",
                                                                missao.getNomeMissao(), novoNome), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    missao.setNomeMissao(novoNome);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 2:
                                                String novoDestino = JOptionPane.showInputDialog("Qual será o novo destino?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar o destino de \"%s\" para \"%s\"?",
                                                                missao.getDestino(), novoDestino), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    missao.setDestino(novoDestino);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 3:
                                                int novaDuracao = Integer.parseInt(JOptionPane.showInputDialog("Qual será a nova duração?"));
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar a duração de \"%d\" para \"%d\"?",
                                                                missao.getDuracaoDias(), novaDuracao), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    missao.setDuracaoDias(novaDuracao);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 0:
                                                JOptionPane.showMessageDialog(null, "Voltando ao menu de recadastramento.", "Voltando",
                                                        JOptionPane.INFORMATION_MESSAGE);
                                                break;
                                            default:
                                                throw new Exception("Digite apenas valores das opções, entre 0 e 3");
                                        }
                                    } catch (Exception ex) {
                                        JOptionPane.showMessageDialog(null, ex.getMessage(), "Valor inválido", JOptionPane.ERROR_MESSAGE);
                                    }
                                }
                                break;
                            case 2:
                                //pergunta qual módulo mostrando seus valores
                                while (opcao2 != 0) {
                                    try {
                                        String novoNome;
                                        String novaDesc;
                                        opcao2 = Integer.parseInt(JOptionPane.showInputDialog(String.format("Digite o número da opção dos módulos que você quer alterar:\nMÓDULO A\n1. Nome: %s\n2. Desc.: %s\n\nMÓDULO B\n3. Nome: %s\n4. Desc.: %s\n\nMÓDULO C\n5. Nome: %s\n6. Desc.: %s\n\n0.Não quero alterar nenhum módulo\n",
                                                moduloA.getNomeModulo(), moduloA.getFuncaoModulo(),
                                                moduloB.getNomeModulo(), moduloB.getFuncaoModulo(),
                                                moduloC.getNomeModulo(), moduloC.getFuncaoModulo())));
                                        switch (opcao2) {
                                            case 1:
                                                novoNome = JOptionPane.showInputDialog("Qual será o novo nome?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar o nome \"%s\" por \"%s\"?",
                                                                moduloA.getNomeModulo(), novoNome), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    moduloA.setNomeModulo(novoNome);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 2:
                                                novaDesc = JOptionPane.showInputDialog("Qual será a nova descrição?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar a função \"%s\" por \"%s\"?",
                                                                moduloA.getFuncaoModulo(), novaDesc), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    moduloA.setFuncaoModulo(novaDesc);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 3:
                                                novoNome = JOptionPane.showInputDialog("Qual será o novo nome?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar o nome \"%s\" por \"%s\"?",
                                                                moduloB.getNomeModulo(), novoNome), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    moduloB.setNomeModulo(novoNome);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 4:
                                                novaDesc = JOptionPane.showInputDialog("Qual será a nova descrição?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar a função \"%s\" por \"%s\"?",
                                                                moduloB.getFuncaoModulo(), novaDesc), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    moduloB.setFuncaoModulo(novaDesc);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 5:
                                                //Aparentemente um case está no mesmo escopo do outro
                                                novoNome = JOptionPane.showInputDialog("Qual será o novo nome?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar o nome \"%s\" por \"%s\"?",
                                                                moduloC.getNomeModulo(), novoNome), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    moduloC.setNomeModulo(novoNome);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 6:
                                                novaDesc = JOptionPane.showInputDialog("Qual será a nova descrição?");
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Tem certeza que deseja alterar a função \"%s\" por \"%s\"?",
                                                                moduloC.getFuncaoModulo(), novaDesc), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                                                    moduloC.setFuncaoModulo(novaDesc);
                                                } else {
                                                    JOptionPane.showMessageDialog(null, "Troca cancelada!", "Não confirmado",
                                                            JOptionPane.INFORMATION_MESSAGE);
                                                }
                                                break;
                                            case 0:
                                                JOptionPane.showMessageDialog(null, "Voltando ao menu de recadastramento.", "Voltando",
                                                        JOptionPane.INFORMATION_MESSAGE);
                                                break;
                                            default:
                                                throw new Exception("Digite apenas valores das opções, entre 0 e 6");
                                        }
                                    } catch (Exception ex) {
                                        JOptionPane.showMessageDialog(null, ex.getMessage(), "Valor inválido!", JOptionPane.ERROR_MESSAGE);
                                    }
                                }
                                break;
                            case 3:
                                while (opcao2 != 0) {
                                    try {
                                        String novoNome = "";
                                        String novoCargo = "";
                                        String novoId = ""; //precisa inicializar porque os valores são recebidos dentro de um if.
                                        opcao2 = Integer.parseInt(JOptionPane.showInputDialog(String.format("Digite o número da tripulante que você quer alterar:\n\n1. Nome: %s\nID: %s\nCargo: %s\n\n2. Nome: %s\nID: %s\nCargo: %s\n\n3. Nome: %s\nID: %s\nCargo: %s\n\n4. Nome: %s\nID: %s\nCargo: %s\n\n0.Não quero alterar nenhum tripulante\n",
                                                tripulante1.getNome(), tripulante1.getId(), tripulante1.getCargo(),
                                                tripulante2.getNome(), tripulante2.getId(), tripulante2.getCargo(),
                                                tripulante3.getNome(), tripulante3.getId(), tripulante3.getCargo(),
                                                tripulante4.getNome(), tripulante4.getId(), tripulante4.getCargo())));
                                        if (opcao2 != 0) {
                                            novoId = JOptionPane.showInputDialog("Digite um novo ID (Clique OK para manter o atual)");
                                            novoNome = JOptionPane.showInputDialog("Digite um novo nome (Clique OK para manter o atual)");
                                            novoCargo = JOptionPane.showInputDialog("Digite um novo cargo (Clique OK para manter o atual)");
                                        }
                                        switch (opcao2) {
                                            case 1:
                                                if (novoNome.equals("")) {
                                                    novoNome = tripulante1.getNome();
                                                }
                                                if (novoCargo.equals("")) {
                                                    novoCargo = tripulante1.getCargo();
                                                }
                                                if (novoId.equals("")) {
                                                    novoId = tripulante1.getId();
                                                }
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Você confirma os novos dados?:\nNome: %s\nID: %s\nCargo: %s",
                                                                novoNome, novoId, novoCargo),
                                                        "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0){
                                                    tripulante1.setNome(novoNome);
                                                    tripulante1.setCargo(novoCargo);
                                                    tripulante1.setId(novoId);
                                                }
                                                break;
                                            case 2:
                                                if (novoNome.equals("")) {
                                                    novoNome = tripulante2.getNome();
                                                }
                                                if (novoCargo.equals("")) {
                                                    novoCargo = tripulante2.getCargo();
                                                }
                                                if (novoId.equals("")) {
                                                    novoId = tripulante2.getId();
                                                }
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Você confirma os novos dados?:\nNome: %s\nID: %s\nCargo: %s",
                                                                novoNome, novoId, novoCargo),
                                                        "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0){
                                                    tripulante2.setNome(novoNome);
                                                    tripulante2.setCargo(novoCargo);
                                                    tripulante2.setId(novoId);
                                                }
                                                break;
                                            case 3:
                                                if (novoNome.equals("")) {
                                                    novoNome = tripulante3.getNome();
                                                }
                                                if (novoCargo.equals("")) {
                                                    novoCargo = tripulante3.getCargo();
                                                }
                                                if (novoId.equals("")) {
                                                    novoId = tripulante3.getId();
                                                }
                                                if (JOptionPane.showConfirmDialog(null,
                                                        String.format("Você confirma os novos dados?:\nNome: %s\nID: %s\nCargo: %s",
                                                                novoNome, novoId, novoCargo),
                                                        "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0){
                                                    tripulante3.setNome(novoNome);
                                                    tripulante3.setCargo(novoCargo);
                                                    tripulante3.setId(novoId);
                                                }
                                                break;
                                            case 0:
                                                JOptionPane.showMessageDialog(null, "Voltando ao menu de recadastramento.", "Voltando",
                                                        JOptionPane.INFORMATION_MESSAGE);
                                                break;
                                            default:
                                                throw new Exception("Digite apenas valores das opções, entre 0 e 4");
                                        }
                                    } catch (Exception ex) {
                                        JOptionPane.showMessageDialog(null, ex.getMessage(), "Valor inválido!", JOptionPane.ERROR_MESSAGE);
                                    }
                                }
                                break;
                            case 0:
                                JOptionPane.showMessageDialog(null, "Saindo de recadastramento.", "Voltando", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            default:
                                throw new Exception("Digite apenas valores das opções, entre 0 e 4");
                        }
                    } catch (Exception ex) {
                        JOptionPane.showMessageDialog(null, ex.getMessage(), "Valor inválido!", JOptionPane.ERROR_MESSAGE);
                    }
                }
            }
        });
        miAjuda.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                JOptionPane.showMessageDialog(null, "SISTEMA DE MONITORAMENTO AURA\nMenu Sistema\n-Editar dados | Permite editar dados de tripulantes e outros\n-Sair | Encerra o programa\n\nMenu Missão:\n-Detalhes | Mostra infromações da missão\n-Módulos | Mostra s módulos da nave\n\nMenu Tripulantes:\n-Analisar tripulante | Permite obter o estado de tripulantes\n-Ver tripulantes | Mostra infromações dos tripulantes\n-Teste de sensores | Simula novos valores para os sensores\n\nMenu Relatório:\n-Ver alertas | mostra os alertas do últim relatório\n-Alerta personalizado | Adiciona um alerta personalizado\n-Ver relatório | Mostra o último relatório\n-Resetar relatório | Limpa o relatório \"criando\" outro\n\nEstados possíveis do tripulante:\n-Estável | Normal\n-Alerta | Algo esá errado\n-Crítico | necessária ação urgentemente", "Manual de Instruções", JOptionPane.INFORMATION_MESSAGE);
            }
        });
        miVisualizarMissao.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                JOptionPane.showMessageDialog(null, missao.detalhesMissao(), "Detalhes da missão", JOptionPane.INFORMATION_MESSAGE);
            }
        });
        miVisualizarModulos.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                JOptionPane.showMessageDialog(null, String.format("MÓDULO A\n%s\n\nMÓDULO B\n%s\n\nMÓDULO C\n%s",
                        moduloA.detalhesModuloEstacao(), moduloB.detalhesModuloEstacao(), moduloC.detalhesModuloEstacao()),
                        "Todos os módulos", JOptionPane.INFORMATION_MESSAGE);
            }
        });
        miEditarModulos.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                int opcao = 10;
                while (opcao != 0) {
                    try {
                        opcao = Integer.parseInt(JOptionPane.showInputDialog(String.format(
                                "Qual módulo você quer editar?\n1. MODULO A: %s\nIluminação: %d%%\nTemperatura: %.1fºC\n\n2. MODULO B: %s\nIluminação: %d%%\nTemperatura: %.1fºC\n\n3. MODULO C: %s\nIluminação: %d%%\nTemperatura: %.1fºC\n\n0. Sair",
                                moduloA.getNomeModulo(), moduloA.getNivelIluminacao(), moduloA.getGrausTemperatura(),
                                moduloB.getNomeModulo(), moduloB.getNivelIluminacao(), moduloB.getGrausTemperatura(),
                                moduloC.getNomeModulo(), moduloC.getNivelIluminacao(), moduloC.getGrausTemperatura())));
                        switch (opcao) {
                            case 1:
                                moduloA.setNivelIluminacao(Integer.parseInt(JOptionPane.showInputDialog(
                                        String.format("Qual será a nova iluminação do/a %s? (0-100)\n Atual: %d%%",
                                                moduloA.getNomeModulo(), moduloA.getNivelIluminacao()))));
                                moduloA.setGrausTemperatura(Integer.parseInt(JOptionPane.showInputDialog(
                                        String.format("Qual será a nova temperatura do/a %s? (16-30)\n Atual: %.1fºC",
                                                moduloA.getNomeModulo(), moduloA.getGrausTemperatura()))));
                                break;
                            case 2:
                                moduloB.setNivelIluminacao(Integer.parseInt(JOptionPane.showInputDialog(
                                        String.format("Qual será a nova iluminação do/a %s? (0-100)\n Atual: %d%%",
                                                moduloB.getNomeModulo(), moduloB.getNivelIluminacao()))));
                                moduloB.setGrausTemperatura(Integer.parseInt(JOptionPane.showInputDialog(
                                        String.format("Qual será a nova temperatura do/a %s? (16-30)\n Atual: %.1fºC",
                                                moduloB.getNomeModulo(), moduloB.getGrausTemperatura()))));
                                break;
                            case 3:
                                moduloC.setNivelIluminacao(Integer.parseInt(JOptionPane.showInputDialog(
                                        String.format("Qual será a nova iluminação do/a %s? (0-100)\n Atual: %d%%",
                                                moduloC.getNomeModulo(), moduloC.getNivelIluminacao()))));
                                moduloC.setGrausTemperatura(Integer.parseInt(JOptionPane.showInputDialog(
                                        String.format("Qual será a nova temperatura do/a %s? (16-30)\n Atual: %.1fºC",
                                                moduloC.getNomeModulo(), moduloC.getGrausTemperatura()))));
                                break;
                            case 0:
                                //nada
                                break;
                            default:
                                throw new Exception("Digite uma opção válida, entre 0 e 3");
                        }

                    } catch (Exception ex) {
                        JOptionPane.showMessageDialog(null, ex.getMessage(), "Opção inválida!", JOptionPane.ERROR_MESSAGE);
                    }
                }
            }
        });
        miAnalisarTripulante.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                int opcao = 10;
                while (opcao != 0) {
                    try {
                        opcao = Integer.parseInt(JOptionPane.showInputDialog(String.format("Qual tripulante você que análisar?\n1. ID%s - %s\n2. ID%s - %s\n3. ID%s - %s\n4. ID%s - %s\n5. TODOS\n0. Voltar",
                                tripulante1.getId(), tripulante1.getNome(), tripulante2.getId(), tripulante2.getNome(),
                                tripulante3.getId(), tripulante3.getNome(), tripulante4.getId(), tripulante4.getNome())));
                        switch (opcao) {
                            case 1:
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante1),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 2:
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante2),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 3:
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante3),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 4:
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante4),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 5:
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante1),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante2),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante3),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante4),
                                        "Análise realizada", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 0:
                                //não mostra nada
                                break;
                            default:
                                throw new Exception("Digite uma das opções mostradas, entre 0 e 5");
                        }
                    } catch (Exception ex) {
                        JOptionPane.showMessageDialog(null, ex.getMessage(), "Valor inválido!", JOptionPane.ERROR_MESSAGE);
                    }
                }
            }
        });
        miVisualizarTripulante.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                int opcao = 10;
                while (opcao != 0) {
                    try {
                        opcao = Integer.parseInt(JOptionPane.showInputDialog(String.format("Qual tripulante você que visualizar?\n1. ID%s - %s\n2. ID%s - %s\n3. ID%s - %s\n4. ID%s - %s\n0. Voltar",
                                tripulante1.getId(), tripulante1.getNome(), tripulante2.getId(), tripulante2.getNome(),
                                tripulante3.getId(), tripulante3.getNome(), tripulante4.getId(), tripulante4.getNome())));
                        switch (opcao) {
                            case 1:
                                JOptionPane.showMessageDialog(null, tripulante1.detalhesTripulante(),
                                        "Detalhes do tripulante", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 2:
                                JOptionPane.showMessageDialog(null, tripulante2.detalhesTripulante(),
                                        "Detalhes do tripulante", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 3:
                                JOptionPane.showMessageDialog(null, tripulante3.detalhesTripulante(),
                                        "Detalhes do tripulante", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 4:
                                JOptionPane.showMessageDialog(null, tripulante4.detalhesTripulante(),
                                        "Detalhes do tripulante", JOptionPane.INFORMATION_MESSAGE);
                                break;
                            case 0:
                                //não mostra nada
                                break;
                            default:
                                throw new Exception("Digite uma das opções mostradas, entre 0 e 4");
                        }
                    } catch (Exception ex) {
                        JOptionPane.showMessageDialog(null, ex.getMessage(), "Valor inválido!", JOptionPane.ERROR_MESSAGE);
                    }
                }
            }
        });
        miRandomizarSensores.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                if (JOptionPane.showConfirmDialog(null, "Tem certeza que deseja randomizar os sensores?\nIsso mudará o valor de todos!\nServe para simular novos estados!", "Simulação de sensores", JOptionPane.YES_NO_OPTION, JOptionPane.WARNING_MESSAGE) == 0) {
                    //Para testes. Apenas esses randoms abaixo uu criei no chat gpt, por que a conta é chata
                    // frequencia cardiaca varia de 30-120
                    //nivel de cortisol vai de 0 a 100
                    //Nivel de sono vai de 0 a 100
                    sensorCorporal1.setFreqCardiacaAtual((int)(Math.random() * 91) + 30);
                    sensorCorporal1.setNivelCortisolAtual((int)(Math.random() * 101));
                    sensorCorporal1.setQualidadeSonoAtual((int)(Math.random() * 101));
                    sensorCorporal2.setFreqCardiacaAtual((int)(Math.random() * 91) + 30);
                    sensorCorporal2.setNivelCortisolAtual((int)(Math.random() * 101));
                    sensorCorporal2.setQualidadeSonoAtual((int)(Math.random() * 101));
                    sensorCorporal3.setFreqCardiacaAtual((int)(Math.random() * 91) + 30);
                    sensorCorporal3.setNivelCortisolAtual((int)(Math.random() * 101));
                    sensorCorporal3.setQualidadeSonoAtual((int)(Math.random() * 101));
                    sensorCorporal4.setFreqCardiacaAtual((int)(Math.random() * 91) + 30);
                    sensorCorporal4.setNivelCortisolAtual((int)(Math.random() * 101));
                    sensorCorporal4.setQualidadeSonoAtual((int)(Math.random() * 101));
                    //analisa tripulante e adiciona novo estado e alertas no relatório
                    JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante1), "Após simulação", JOptionPane.INFORMATION_MESSAGE);
                    JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante2), "Após simulação", JOptionPane.INFORMATION_MESSAGE);
                    JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante3), "Após simulação", JOptionPane.INFORMATION_MESSAGE);
                    JOptionPane.showMessageDialog(null, missao.analisarTripulante(relatorio, tripulante4), "Após simulação", JOptionPane.INFORMATION_MESSAGE);
                }
            }
        });
        miVisualizarAlertas.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                JOptionPane.showMessageDialog(null, relatorio.getAlertas(), "Alertas até o momento", JOptionPane.INFORMATION_MESSAGE);
            }
        });
        miAlertaPersonalizado.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                alertaPersonalizado = new Alerta();
                String msgAlerta = alertaPersonalizado.gerarAlerta(JOptionPane.showInputDialog("Esse alerta vai para o relatório qual mensagem personalizada você deseja escrever?"));
                if (JOptionPane.showConfirmDialog(null,
                        String.format("Tem certeza que deseja criar o alerta abaixo no relatório?\n\n%s",
                                msgAlerta), "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.QUESTION_MESSAGE) == 0) {
                    relatorio.setAlertas(msgAlerta);
                }
            }
        });
        miVisualizarRelatorio.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                JOptionPane.showMessageDialog(null, relatorio.detalhesRelatorio(),
                        "Relatório atual", JOptionPane.INFORMATION_MESSAGE);
            }
        });
        miReiniciarRelatorio.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                if (JOptionPane.showConfirmDialog(null, "Tem certeza que deseja resetar o relatório?\nIsso apagará alertas antigos!\nTambém mudará a data e hora dele para as atuais!", "Confirme", JOptionPane.YES_NO_OPTION, JOptionPane.WARNING_MESSAGE) == 0) {
                    relatorio = new Relatorio();
                    JOptionPane.showMessageDialog(null, "Relatório resetado!", "Concluído", JOptionPane.INFORMATION_MESSAGE);
                }

            }
        });
    }
    public static void main(String[] args) {
        GUIPrincipal frame = new GUIPrincipal();
        frame.setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        Dimension tela = Toolkit.getDefaultToolkit().getScreenSize();
        frame.setLocation((tela.width - frame.getSize().width) / 2 ,
                (tela.height - frame.getSize().height) / 2);
        frame.setVisible(true);



    }
}
