package br.com.fiap.bean;

import javax.swing.*;

/**
 * Gerencia os aspectos gerais da missão.
 * @author murilo-a-souza
 * @since Java 21
 */
public class Missao {
    private String nomeMissao;
    private String destino;
    private int duracaoDias;
    public Missao(){}
    public Missao(String nomeMissao, String destino, int duracaoDias) {
        this.nomeMissao = nomeMissao;
        this.destino = destino;
        setDuracaoDias(duracaoDias);
    }
    public String getNomeMissao() {
        return nomeMissao;
    }
    public void setNomeMissao(String nomeMissao) {
        this.nomeMissao = nomeMissao;
    }
    public String getDestino() {
        return destino;
    }
    public void setDestino(String destino) {
        this.destino = destino;
    }
    public int getDuracaoDias() {
        return duracaoDias;
    }
    public void setDuracaoDias(int duracaoDias) {
        try {
            if (duracaoDias > 0) {
                this.duracaoDias = duracaoDias;
            } else {
                throw new RuntimeException("Digite apenas números naturais acima de 0.");
            }
        } catch (Exception e) {
            JOptionPane.showMessageDialog(null, e.getMessage(), "Valor inválido", JOptionPane.ERROR_MESSAGE);
        }

    }

    /**
     * Gera um texto mostrando informações da missão.
     * @return o texto formatado com detalhes da missão.
     */
    public String detalhesMissao(){
        return String.format("Missão %s\nDestino: %s\nDuração: %d", nomeMissao, destino, duracaoDias);
    }

    /**
     * Analisa um tripulante e calcula seu estado, podendo gerar alertas.
     * @param relatorio um relatório que armazenará alertas
     * @param tripulante o tripulante que será analisado
     * @return um texto mostrando o estado do tripulante analisado
     */
    public String analisarTripulante(Relatorio relatorio, Tripulante tripulante){
        //Retorna a situação do tripulante, para "Analisar tripulante não parecer vazio,
        // mas indica o que deve se fazer depois, como ver o relatório
        Sensor sensorMedicao = tripulante.getSensorRelogio();
        int freqCardiaca = sensorMedicao.getFreqCardiacaAtual();
        int nivelCortisol = sensorMedicao.getNivelCortisolAtual();
        int qualidadeSono = sensorMedicao.getQualidadeSonoAtual();
        /* Estável  -> freqC 60-100             && cortisol <= 20       && sono >= 70
           Alerta   -> freqC < 60 ou > 100-120  || cortisol entre20-30  || sono entre 50-70
           Critico  -> freqC < 50 ou > 120      || cortisol > 30        || sono < 50
           Se o nível critico não for atingido, ele vai veriicar se é alerta, se não ele mantém o padrão/troca (se estivesse outro)
         */
        if (freqCardiaca < 50 || freqCardiaca > 120 || nivelCortisol > 30 || qualidadeSono < 50) {
            tripulante.setEstado("Crítico");
            Alerta alertaCritico = new Alerta();
            relatorio.setQtdeAlertas(1);
            relatorio.setAlertas(alertaCritico.gerarAlerta(tripulante));
        } else if (freqCardiaca < 60 || freqCardiaca > 100 || nivelCortisol > 20 || qualidadeSono < 70) {
            tripulante.setEstado("Alerta");
            Alerta alertaMedio = new Alerta();
            relatorio.setQtdeAlertas(1);
            relatorio.setAlertas(alertaMedio.gerarAlerta(tripulante));
        } else {
            tripulante.setEstado("Estável");
        }
        return String.format("%s está em estado \"%s\", veja os detalhes desse tripulante ou relatório para mais detalhes.",
                tripulante.getNome(), tripulante.getEstado());
    }
}
