# TPP | Pysim

Simulación de protocolo de ruteo a nivel dispositivo
--

Este simulador permite probar el algoritmo de ruteo en Python utilizando Docker. La simulación consiste de:

- Dispositivo `root` que puede comunicarse con Internet y realizar un nateo básico (simple reemplazo de IPs).
- Dispositivo `home` que provee una dirección IP al contenedor en que corre de modo de poder probar distintos comandos
  dentro del mismo (ej: ping, curl, dig).
- Dispositivos `forwarder` que implementan la lógica de ruteo
- Simulación de interfaces inalámbricas muy sencilla utilizando sockets de Unix

Cada contenedor corre un único proceso que a su vez corre 5 hilos: un hilo para cada `forwarder` y un hilo para el
dispositivo central (`root` o `home`).

## Para correr el simulador

Ejecutar `docker-compose up` para levantar una red muy simple con tres nodos:

- `root`: Nodo `root`, conectado a internet, provee la red 10.0.0.0/8
- Dos réplicas de `home`: Serán asignadas dinámicamente a cada nodo configurado en `config/config.json`.
  Ver [config.md](config/config.md) para más información.

Se pueden agregar más nodos modificando el archivo `config.json` y actualizando la cantidad de réplicas necesarias en
el archivo `docker-compose.yml`.

## Para probar comandos simples

Con el simulador corriendo, se puede ingresar en los contenedores de los nodos no-root para generar tráfico de pruebas.
A continuación se presentan algunos ejemplos sencillos.

### Ver qué IPs asigna la casa de un nodo particular

Ingresar al contenedor correspondiente y ejecutar una shell adentro (`docker exec -it tpp-pysim-node-home-1 sh`). En la
shell dentro del contenedor, usar `ip a` para ver qué IP fue asignada.

> NOTA: El `-1` al final del nombre indica el número de réplica que se está ejecutando. Las réplicas cambian de lugar
> eventualmente, ya que Docker se encarga de asignarlas. Revisar en logs si se está buscando una réplica particular.

Ejemplo:

```bash
$ docker exec -it tpp-pysim-node-home-2 sh
/app # ip a
1: lo: <LOOPBACK,UP,LOWER_UP> mtu 65536 qdisc noqueue state UNKNOWN group default qlen 1000
    link/loopback 00:00:00:00:00:00 brd 00:00:00:00:00:00
    inet 127.0.0.1/8 scope host lo
       valid_lft forever preferred_lft forever
    inet6 ::1/128 scope host proto kernel_lo 
       valid_lft forever preferred_lft forever
2: tun0: <POINTOPOINT,MULTICAST,NOARP,UP,LOWER_UP> mtu 1500 qdisc fq_codel state UNKNOWN group default qlen 500
    link/none 
    inet 10.192.0.100/13 scope global tun0
       valid_lft forever preferred_lft forever
    inet6 fe80::2bf1:bfcc:ade4:8d76/64 scope link stable-privacy proto kernel_ll 
       valid_lft forever preferred_lft forever
```

Podemos ver que la IP asignada fue `10.192.0.100` dentro de la subred `10.192.0.0/13`.

### Hacer un ping desde el nodo `rs` hacia el nodo `re`

Para hacer el ping necesitamos saber qué IP dentro de la red fue asignada a dicho nodo (no se puede usar el DNS de
Docker). Luego de inspeccionar vemos que `node-rs` tiene la IP `10.192.0.100` mientras que `node-re`
tiene `10.160.0.100`. Ingresamos en la shell de `node-rs` y ejecutamos el comando ping normalmente:

```bash
/app # ping 10.160.0.100
PING 10.160.0.100 (10.160.0.100) 56(84) bytes of data.
64 bytes from 10.160.0.100: icmp_seq=1 ttl=52 time=61.9 ms
64 bytes from 10.160.0.100: icmp_seq=2 ttl=52 time=87.8 ms
64 bytes from 10.160.0.100: icmp_seq=3 ttl=52 time=78.9 ms
64 bytes from 10.160.0.100: icmp_seq=4 ttl=52 time=57.2 ms
^C
--- 10.160.0.100 ping statistics ---
4 packets transmitted, 4 received, 0% packet loss, time 3006ms
rtt min/avg/max/mdev = 57.171/71.439/87.845/12.445 ms
/app # 
```

También podemos hacer ping a Internet:

```bash
app # ping 8.8.8.8
PING 8.8.8.8 (8.8.8.8) 56(84) bytes of data.
64 bytes from 8.8.8.8: icmp_seq=1 ttl=105 time=42.6 ms
64 bytes from 8.8.8.8: icmp_seq=2 ttl=105 time=71.7 ms
^C
--- 8.8.8.8 ping statistics ---
3 packets transmitted, 2 received, 33.3333% packet loss, time 2004ms
rtt min/avg/max/mdev = 42.625/57.162/71.699/14.537 ms
/app # 
```
