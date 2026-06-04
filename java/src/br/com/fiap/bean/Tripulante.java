package br.com.fiap.bean;
/**
 * Um tripulante da missão
 * @author murilo-a-souza
 * @since Java 21
 */
public class Tripulante {
    private String nome;
    private String id;
    private String cargo;
    // Todo tripulante começa como "estável"
    private String estado = "Estável";
    private Sensor sensorRelogio;
    private ModuloEstacao moduloAtual;

    public Tripulante(){}
    public Tripulante(String nome, String id, String cargo, Sensor sensorRelogio, ModuloEstacao moduloAtual) {
        this.nome = nome;
        this.id = id;
        this.cargo = cargo;
        this.moduloAtual = moduloAtual;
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
    public ModuloEstacao getModuloAtual() {
        return moduloAtual;
    }
    public void setModuloAtual(ModuloEstacao moduloAtual) {
        this.moduloAtual = moduloAtual;
    }

    /**
     * Mostra as informações do tripulante.
     * @return Nome, ID, cargo, estado atual, módulo em que se encontra e dados do sensor
     */
    public String detalhesTripulante(){
        return String.format("Nome: %s\nID: %s\nCargo: %s\nEstado: %s\nMódulo Atual: %s\n%s",
                nome, id, cargo, estado, moduloAtual.getNomeModulo(), sensorRelogio.detalhesSensor());
    }
}
