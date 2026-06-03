package br.com.fiap.bean;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;

public class Alerta {
    public Alerta(){}

    public String gerarAlerta(Tripulante tripulante){
        LocalDateTime dataAlerta = LocalDateTime.now();
        DateTimeFormatter dTF = DateTimeFormatter.ofPattern("dd/MM/yyyy - HH:mm:ss");
        //Elaborei um esquema para mostrar apenas o primeiro nome do tripulante, pegando da posição 0 até a posição do primeiro espaço
        return String.format("ALERTA (%s) - Tripulante %s em condição %s, está atualmente no Módulo: %s",
                dataAlerta.format(dTF), tripulante.getNome().substring(0,tripulante.getNome().indexOf(" ")),
                tripulante.getEstado().toUpperCase(), tripulante.getModuloAtual().getNomeModulo());
    }
    public String gerarAlerta(String mensagemPersonalizada){
        LocalDateTime dataAlerta = LocalDateTime.now();
        DateTimeFormatter dTF = DateTimeFormatter.ofPattern("dd/MM/yyyy - HH:mm:ss");
        //Elaborei um esquema para mostrar apenas o primeiro nome do tripulante, pegando da posição 0 até a posição do primeiro espaço
        return String.format("ALERTA (%s) - %s", dataAlerta.format(dTF), mensagemPersonalizada);
    }
}
