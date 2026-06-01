package br.com.fiap.bean;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class Alerta {
    private String mensagem;
    public Alerta(){}
    public String getMensagem() {
        return mensagem;
    }
    public void setMensagem(String mensagem) {
        this.mensagem = mensagem;
    }

    public String registrarAlerta(String mensagem){
        LocalDateTime dataAlerta = LocalDateTime.now();
        DateTimeFormatter dTF = DateTimeFormatter.ofPattern("dd/MM/yyyy - HH:mm:ss");
        return String.format("ALERTA (%s) - Tripulante %s em condição",
                dataAlerta.format(dTF), mensagem);
    }
}
