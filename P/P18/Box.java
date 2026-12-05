import javax.swing.BoxLayout;
import javax.swing.JButton;
import javax.swing.JFrame;

public class Box extends JFrame {
    
    public static void main(String[] args) {
        Box ventana = new Box();
        ventana.setTitle("Ejemplo de Box Layout");
        ventana.setSize(300, 300);
        ventana.setDefaultCloseOperation(EXIT_ON_CLOSE);

        ventana.setLayout(new BoxLayout(ventana.getContentPane(), BoxLayout.Y_AXIS));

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
