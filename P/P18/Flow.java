import javax.swing.JButton;
import javax.swing.JFrame;
import java.awt.FlowLayout;

public class Flow extends JFrame {

    public static void main(String[] args) {
        Flow ventana = new Flow();

        ventana.setTitle("Ejemplo de Flow Layout");
        ventana.setSize(300, 300);
        ventana.setDefaultCloseOperation(EXIT_ON_CLOSE);

        ventana.setLayout(new FlowLayout());

        JButton btn1 = new JButton("1");
        JButton btn2 = new JButton("2");
        JButton btn3 = new JButton("3");
        JButton btn4 = new JButton("4");

        ventana.add(btn1);
        ventana.add(btn2);
        ventana.add(btn3);
        ventana.add(btn4);
        
        ventana.setVisible(true);
    }

}
