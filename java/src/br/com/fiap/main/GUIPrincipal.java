package br.com.fiap.main;

import br.com.fiap.bean.*;

import java.awt.Container;
import java.awt.Dimension;
import java.awt.Toolkit;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;
import javax.swing.*;

@SuppressWarnings("serial")
public class GUIPrincipal extends JFrame{
    //atributos que usam as classes criadas, melhor jeito que encontrei
    //já sã declaados valores para facilitar testes do projeto, mas podem ser modificados pelo usuário depois
    private Missao missao = new Missao("Mars Colony", "Marte", 1500);
    private Relatorio relatorio = new Relatorio();
    private ModuloEstacao modulo1 = new ModuloEstacao("Cabine de controle", "Comanda a operação");
    private ModuloEstacao modulo2 = new ModuloEstacao("Plantações", "Mantém as plantações da equipe");
    private ModuloEstacao modulo3 = new ModuloEstacao("Laboratório", "Máquinas, processos químicos e estudos");
    private Sensor sensorCorporal1 = new Sensor();
    private Sensor sensorCorporal2 = new Sensor();
    private Sensor sensorCorporal3 = new Sensor();
    private Sensor sensorCorporal4 = new Sensor();
    private Tripulante tripulante1 = new Tripulante("Sophia Nakamura", "13", "Comandante",
            sensorCorporal1, modulo1);
    private Tripulante tripulante2 = new Tripulante("Murilo Souza", "14", "Engenheiro de sistemas",
            sensorCorporal2, modulo3);
    private Tripulante tripulante3 = new Tripulante("Carlos Franco", "22", "Engenheiro de robótica",
            sensorCorporal3, modulo3);
    private Tripulante tripulante4 = new Tripulante("Henrique Bonachela", "67", "Engenheiro Agronomo",
            sensorCorporal4, modulo2);
    //módulos JFrame
    private Container contentPane;
    private JMenuBar mnBarra;
    private JMenu mnSistema, mnTripulante, mnMissao, mnRelatorio;
    private JMenuItem miSair, miRecadastrarDados, miVisualizarTripulante, miVisualizarMissao, miVisualizarModulos, miAnalisarTripulante, miVisualizarAlertas, miVisualizarRelatorio, miAlertaPersonalizado, miReiniciarRelatorio;

    public GUIPrincipal(){
        inicializarComponentes();
        definirEventos();
    }
    private void inicializarComponentes(){
        setTitle("Janela Principal");
        setBounds(0,0,600,400);
        contentPane = getContentPane();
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
        miRecadastrarDados = new JMenuItem("Recadastrar dados");
        //Executa a análise de
        miAnalisarTripulante = new JMenuItem("Analisar tripulante");
        //mostra .detalhesTripulante
        miVisualizarTripulante = new JMenuItem("Detalhes do tripulantes");
        miVisualizarMissao = new JMenuItem("Detalhes da missão");
        miVisualizarModulos = new JMenuItem("Visualizar módulos");
        miVisualizarAlertas = new JMenuItem("Visualizar alertas");
        miVisualizarRelatorio = new JMenuItem("Visualizar relatório");
        miAlertaPersonalizado = new JMenuItem("Alerta personalizado");
        miReiniciarRelatorio = new JMenuItem("Resetar relatório");

        setJMenuBar(mnBarra);
        mnBarra.add(mnSistema);
        mnBarra.add(mnMissao);
        mnBarra.add(mnTripulante);
        mnBarra.add(mnRelatorio);
        mnSistema.add(miSair);
        mnSistema.add(miRecadastrarDados);
        mnTripulante.add(miAnalisarTripulante);
        mnMissao.add(miVisualizarMissao);
        mnMissao.add(miVisualizarModulos);
        mnTripulante.add(miVisualizarTripulante);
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

            }
        });
        miAnalisarTripulante.addActionListener(new ActionListener() {
            @Override
            public void actionPerformed(ActionEvent e) {
                JOptionPane.showMessageDialog(null, "Ola");
                contentPane.removeAll();
                contentPane.validate();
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
