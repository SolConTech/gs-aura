package br.com.fiap.bean;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class Alerta {
    public Alerta(){}

    public String gerarAlerta(String nomeTripulante, String estado){
        LocalDateTime dataAlerta = LocalDateTime.now();
        DateTimeFormatter dTF = DateTimeFormatter.ofPattern("dd/MM/yyyy - HH:mm:ss");
        //Fiz um esquema pra mostrar apenas o primeiro nome do tripulante, pegando da posição 0 até a posição do primeiro espaço
        return String.format("ALERTA (%s) - Tripulante %s em condição %s",
                dataAlerta.format(dTF), nomeTripulante.substring(0,nomeTripulante.indexOf(" ")), estado.toUpperCase());
    }
}
