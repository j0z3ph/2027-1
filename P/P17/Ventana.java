import java.awt.event.WindowAdapter;
import java.awt.event.WindowEvent;
import java.awt.event.WindowListener;

import javax.swing.JButton;
import javax.swing.JFrame;
import javax.swing.JLabel;

public class Ventana extends JFrame {
    
    public Ventana() {
        this.setTitle("Hola Window");
        this.setSize(300, 300);

        

        JButton button = new JButton("Soy uyn boton");
        this.add(button);

        JLabel label = new JLabel("Holi");
        this.add(label);

        // Suscribimos a un evento de ventana
        addWindowListener(new WindowAdapter() {
            @Override
            public void windowClosing(WindowEvent e) {
                System.exit(0);
            }
        });
    }

    public static void main(String[] args) {
        Ventana ventana = new Ventana();

        ventana.setVisible(true);
    }
}
