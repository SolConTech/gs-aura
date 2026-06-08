package br.com.fiap.bean;
/**
 * Detecta dados dos tripulantes.
 * @author murilo-a-souza
 * @since Java 21
 */
public class Sensor {
    private int freqCardiacaAtual = 90; //valor padrão, comum em adultos
    private int nivelCortisolAtual = 15; //valor padrão, comum em adultos
    private int qualidadeSonoAtual = 100; //valor padrão, presumida de um bom sono, varia de 0 a 100%
    public Sensor(){}
    //nenhum vai ter validação, o intuito dessa classe é representar um sensor real, não interação com o usuário
    public int getFreqCardiacaAtual() {
        return freqCardiacaAtual;
    }
    public void setFreqCardiacaAtual(int freqCardiacaAtual) {
        this.freqCardiacaAtual = freqCardiacaAtual;
    }
    public int getNivelCortisolAtual() {
        return nivelCortisolAtual;
    }
    public void setNivelCortisolAtual(int nivelCortisolAtual) {
        this.nivelCortisolAtual = nivelCortisolAtual;
    }
    public int getQualidadeSonoAtual() {
        return qualidadeSonoAtual;
    }
    public void setQualidadeSonoAtual(int qualidadeSonoAtual) {
        this.qualidadeSonoAtual = qualidadeSonoAtual;
    }
    /**
     * Mostra os valores atuais do sensor.
     * @return Frequencia cardíaca, Nível de Cortisol e Qualidade do Sono atuais.
     */
    public String detalhesSensor(){
        return String.format("Frequência cardíaca: %dbpm\nNível de cortisol: %dmcg/dL\nQualidade do sono: %d%%",
                freqCardiacaAtual, nivelCortisolAtual, qualidadeSonoAtual);
    }
}
