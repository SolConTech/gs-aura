package br.com.fiap.bean;

public class Relatorio {
    private int qtdeAlertas;
    private String alertas;
    public Relatorio() {}
    public int getQtdeAlertas() {
        return qtdeAlertas;
    }
    public void setQtdeAlertas(int qtdeAlertas) {
        this.qtdeAlertas = qtdeAlertas;
    }
    public String getAlertas() {
        return alertas;
    }
    public void setAlertas(String alertas) {
        this.alertas = alertas;
    }

}
