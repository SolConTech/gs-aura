package br.com.fiap.bean;

public class Sensor {
    private int freqCardiacaAtual;
    private int nivelCortisolAtual;
    private int qualidadeSonoAtual;
    public Sensor(){}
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
}
