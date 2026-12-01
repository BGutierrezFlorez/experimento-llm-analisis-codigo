import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.time.format.DateTimeParseException;

public class JavaHoraActual {
    public static void main(String[] args) {
        // Entrada original con espacios exteriores
        String fechaEntrada = " 2026-11-20 ";
        
        // Definición del formateador según el patrón dd-MM-yyyy
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("dd-MM-yyyy");
        
        try {
            // Paso 1: Parsear la cadena de entrada al objeto LocalDate
            // El parseador maneja automáticamente los espacios exteriores si se configura o si es estándar en versiones recientes,
            // pero para ser explícito y robusto, podemos limpiar primero.
            String fechaLimpia = fechaEntrada.trim();
            LocalDate fechaObjeto = LocalDate.parse(fechaLimpia);

            // Paso 2: Formatear el objeto LocalDate usando el formateador definido
            // Aquí se llama a formatter.format con el objeto fechaObjeto
            String fechaFormateada = formatter.format(fechaObjeto);

            System.out.println("Fecha formateada: " + fechaFormateada);

        } catch (DateTimeParseException e) {
            System.err.println("Error al convertir la fecha: " + e.getMessage());
        }
    }
}
