import javax.swing.JButton;
import javax.swing.JFrame;
import java.awt.GridLayout;

public class Grid extends JFrame {
    
    public static void main(String[] args) {
        Border ventana = new Border();
        ventana.setTitle("Ejemplo de Grid Layout");
        ventana.setSize(300, 300);
        ventana.setDefaultCloseOperation(EXIT_ON_CLOSE);

        JButton btn1 = new JButton("1");
        JButton btn2 = new JButton("2");
        JButton btn3 = new JButton("3");
        JButton btn4 = new JButton("4");
        JButton btn5 = new JButton("5");
        JButton btn6 = new JButton("6");

        ventana.add(btn1);
        ventana.add(btn2);
        ventana.add(btn3);
        ventana.add(btn4);
        ventana.add(btn5);
        ventana.add(btn6);

        ventana.setLayout(new GridLayout(3, 2));
        
        ventana.setVisible(true);
    }
}
