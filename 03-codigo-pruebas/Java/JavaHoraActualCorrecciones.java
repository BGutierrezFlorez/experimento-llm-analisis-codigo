import java.time.LocalDate;
import java.time.format.DateTimeFormatter;

public class JavaHoraActual {
    public static void main(String[] args) {
        // Opción A: Usar la fecha REAL del sistema (Recomendado para "Hora Actual")
        LocalDate fechaParaConvertir = LocalDate.now(); 
        
        // Definimos el formateador con el patrón dd-MM-yyyy
        DateTimeFormatter formatter = DateTimeFormatter.ofPattern("dd-MM-yyyy");

        // Opción B: Si querías formatear la cadena que escribiste literalmente ("2026-11-20")
        LocalDate fechaEspecífica = LocalDate.parse("2026-11-20"); 

        // El error original estaba aquí: intentando llamar .format() a un String.
        // Ahora llamamos el método corrector sobre el objeto LocalDate
        
        String formateStringFuturo = fechaParaConvertir.format(formatter); 
        
        System.out.println("Fecha actual (hoy): " + formateStringFuturo);
        
        String formateStringFija = fechaEspecifica.format(formatter); // Si quisieras el 20 de Noviembre del 26
        
        System.out.println("Fecha específica (2026-11-20): " + formateStringFija);
    }
}