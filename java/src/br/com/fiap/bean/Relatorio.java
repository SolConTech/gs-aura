package br.com.fiap.bean;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
/**
 * Mostra logs de alertas.
 * @author murilo-a-souza
 * @since Java 21
 */
public class Relatorio {
    /* No momento que o relatório é gerado ele deve conter a data atual, uma constante privada,
    porque ela deve ser usada apenas no metodo de detalhes */
    private final LocalDateTime DATA_CRIACAO_RELATORIO = LocalDateTime.now();
    private int qtdeAlertas = 0;
    private String alertas = "";
    public Relatorio() {}
    public int getQtdeAlertas() {
        return qtdeAlertas;
    }
    public void setQtdeAlertas(int qtdeAlertas) {
        //Alertas de um relatório nunca devem diminuir, mas a cada novo eles devem aumentar
        //Não tem interação com usuário
        this.qtdeAlertas += qtdeAlertas;
    }
    public String getAlertas() {
        return alertas;
    }
    public void setAlertas(String alertas) {
        //novos alertas no relatório são concatenados na String antuiga
        this.alertas = this.alertas + "\n" + alertas;
    }

    /**
     * Formata um texto com a data do relatório, e informações sobre alertas.
     * @return o texto formatado
     */
    public String detalhesRelatorio(){
        DateTimeFormatter dTF = DateTimeFormatter.ofPattern("dd/MM/yyyy - HH:mm:ss");
        return String.format("Data do relatório: %s\nQtde. de Alertas: %d\nAlertas: %s",
                DATA_CRIACAO_RELATORIO.format(dTF), qtdeAlertas, alertas);
    }
}
