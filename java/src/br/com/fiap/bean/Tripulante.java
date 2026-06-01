package br.com.fiap.bean;

import javax.swing.*;

public class Tripulante {
    private String nome;
    private String id;
    private String cargo;
    // Todo tripulante começa como "estável"
    private String estado = "Estável";
    private Sensor sensorRelogio;

    public Tripulante(){}
    public Tripulante(String nome, String id, String cargo, Sensor sensorRelogio) {
        this.nome = nome;
        this.id = id;
        this.cargo = cargo;
        this.sensorRelogio = sensorRelogio;
    }

    public String getNome() {
        return nome;
    }
    public void setNome(String nome) {
        this.nome = nome;
    }
    public String getId() {
        return id;
    }
    public void setId(String id) {
        this.id = id;
    }
    public String getCargo() {
        return cargo;
    }
    public void setCargo(String cargo) {
        this.cargo = cargo;
    }
    public int getQtdeAlerta() {
        return qtdeAlerta;
    }
    public void setQtdeAlerta(int qtdeAlerta) {
        /*Começa em zero
          Apenas deve ser natural (inteiros positivos)
          Porém não tem entradas do usuário.*/
        this.qtdeAlerta += qtdeAlerta;
    }
    public String getEstado() {
        return estado;
    }
    public void setEstado(String estado) {
        /*Estado deve ser estável, alerta ou crítico,
          mas não tem entrada do usuário,
          é definido pelo sistema dependendo da condição do usuário.*/
        this.estado = estado;
    }
    public Sensor getSensorRelogio() {
        return sensorRelogio;
    }
    public void setSensorRelogio(Sensor sensorRelogio) {
        this.sensorRelogio = sensorRelogio;
    }

    public String registrarEstado(int freqCardiaca, int nivelCortisol, int qualidadeSono){
        //Essa classe que altera o estado do tripulante usando os dads da casse sensor (que irl seia um smart watch de medição)
        /* Estável  -> freqC 60-100             && cortisol <= 20   && sono >= 70
           Alerta   -> freqC < 60 ou > 100-120  || cortisol 20-30   || sono 50-70
           Critico  -> freqC < 50 ou > 120      || cortisol > 30    || sono < 50
           Se o nível critico não for atingido, ele vai veriicar se é alerta, se não ele mantém o padrão o troca se estivesse outro
         */
        if (freqCardiaca < 50 || freqCardiaca > 120 || nivelCortisol > 30 || qualidadeSono < 50) {
            estado = "Crítico";
        } else if (freqCardiaca < 60 || freqCardiaca > 100 || nivelCortisol > 20 || qualidadeSono < 60) {
            estado = "Alerta";
        } else {
            estado = "Estável";
        }
        return estado;
    }
}
