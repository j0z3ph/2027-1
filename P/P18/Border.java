import javax.swing.JButton;
import javax.swing.JFrame;
import java.awt.BorderLayout;

public class Border extends JFrame {
    
    public static void main(String[] args) {
        Border ventana = new Border();
        ventana.setTitle("Ejemplo de Border Layout");
        ventana.setSize(300, 300);
        ventana.setDefaultCloseOperation(EXIT_ON_CLOSE);

        JButton btn1 = new JButton("Norte");
        JButton btn2 = new JButton("Sur");
        JButton btn3 = new JButton("Este");
        JButton btn4 = new JButton("Oeste");
        JButton btn5 = new JButton("Centro");

        ventana.add(btn1, BorderLayout.NORTH);
        ventana.add(btn2, BorderLayout.SOUTH);
        ventana.add(btn3, BorderLayout.EAST);
        ventana.add(btn4, BorderLayout.WEST);
        ventana.add(btn5, BorderLayout.CENTER);
        
        ventana.setVisible(true);
    }
}
