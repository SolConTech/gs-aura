package br.com.fiap.bean;

import javax.swing.*;
/**
 * Representa um módulo da estação/nave da missão.
 * @author murilo-a-souza
 * @since Java 21
 */
public class ModuloEstacao {
    private String nomeModulo;
    private String funcaoModulo;
    //Iluminação e temperatura padrão de módulos são deifnidas
    private int nivelIluminacao = 100; //É porcentagem de 0-100
    private float grausTemperatura = 23; //É Graus de 16-30
    public ModuloEstacao() {}
    public ModuloEstacao(String nomeModulo, String funcaoModulo) {
        this.nomeModulo = nomeModulo;
        this.funcaoModulo = funcaoModulo;
    }
    public String getNomeModulo() {
        return nomeModulo;
    }
    public void setNomeModulo(String nomeModulo) {
        this.nomeModulo = nomeModulo;
    }
    public String getFuncaoModulo() {
        return funcaoModulo;
    }
    public void setFuncaoModulo(String funcaoModulo) {
        this.funcaoModulo = funcaoModulo;
    }
    public int getNivelIluminacao() {
        return nivelIluminacao;
    }
    public void setNivelIluminacao(int nivelIluminacao) {
        try {
            if (nivelIluminacao <= 100 && nivelIluminacao >= 0) {
                this.nivelIluminacao = nivelIluminacao;
            } else {
                //Deixa como 100 (o padrão)
                this.nivelIluminacao = 100;
                throw new Exception("Iluminação do módulo deve variar entre 0 e 100!");
            }
        } catch (Exception e) {
            JOptionPane.showMessageDialog(null, e.getMessage(), "Valor inválido!", JOptionPane.ERROR_MESSAGE);
        }
    }
    public float getGrausTemperatura() {
        return grausTemperatura;
    }
    public void setGrausTemperatura(float grausTemperatura) {
        try {
            if (grausTemperatura <= 30 && grausTemperatura >= 16) {
                this.grausTemperatura = grausTemperatura;
            } else {
                //Deixa como 23 (o padrão)
                this.grausTemperatura = 23;
                throw new Exception("Temperatura do módulo deve variar entre 16 e 30!");
            }
        } catch (Exception e) {
            JOptionPane.showMessageDialog(null, e.getMessage(), "Valor inválido!", JOptionPane.ERROR_MESSAGE);
        }
    }

    /**
     * Mostra as informações de um módulo.
     * @return Nome, Descrição, Iluminação e temperatura do módulo
     */
    public String detalhesModuloEstacao(){
        return String.format("Nome: %s\nDesc.: %s\nIluminação: %d%%\nTemperatura: %.1fº",
                nomeModulo, funcaoModulo, nivelIluminacao, grausTemperatura);
    }
}
