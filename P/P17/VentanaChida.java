import javax.swing.JButton;
import javax.swing.JFrame;

public class VentanaChida extends JFrame {
    
    public  VentanaChida() {
        this.setTitle("La Chida");
        this.setSize(300, 300);
        this.setDefaultCloseOperation(EXIT_ON_CLOSE);
        this.setLayout(null);

        JButton b = new JButton("Boton");
        b.setLocation(100,100-25);
        b.setSize(100, 100);
        this.add(b);

        this.setVisible(true);
    }

    public static void main(String[] args) {
        VentanaChida lachida = new VentanaChida();
    }
}
