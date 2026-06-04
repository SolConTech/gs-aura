package br.com.fiap.bean;

import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
/**
 * Cria alertas para relatórios.
 * @author murilo-a-souza
 * @since Java 21
 */
public class Alerta {
    public Alerta(){}

    /**
     * Formata um alerta com a data atual.
     * @param tripulante dá os valores que personalizaram o alerta
     * @return o texto do alerta formatado
     */
    public String gerarAlerta(Tripulante tripulante){
        LocalDateTime dataAlerta = LocalDateTime.now();
        DateTimeFormatter dTF = DateTimeFormatter.ofPattern("dd/MM/yyyy - HH:mm:ss");
        //Elaborei um esquema para mostrar apenas o primeiro nome do tripulante, pegando da posição 0 até a posição do primeiro espaço
        return String.format("ALERTA (%s) - Tripulante %s em condição %s, está atualmente no módulo %s",
                dataAlerta.format(dTF), tripulante.getNome().substring(0,tripulante.getNome().indexOf(" ")),
                tripulante.getEstado().toUpperCase(), tripulante.getModuloAtual().getNomeModulo());
    }

    /**
     * Formata um alerta personalizado com a data atual.
     * @param mensagemPersonalizada texto que será colocado no alerta
     * @return o texto do alerta formatado
     */
    public String gerarAlerta(String mensagemPersonalizada){
        LocalDateTime dataAlerta = LocalDateTime.now();
        DateTimeFormatter dTF = DateTimeFormatter.ofPattern("dd/MM/yyyy - HH:mm:ss");
        //Elaborei um esquema para mostrar apenas o primeiro nome do tripulante, pegando da posição 0 até a posição do primeiro espaço
        return String.format("ALERTA (%s) - %s", dataAlerta.format(dTF), mensagemPersonalizada);
    }
}
