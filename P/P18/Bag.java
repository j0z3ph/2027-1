import javax.swing.JButton;
import javax.swing.JFrame;
import java.awt.GridBagConstraints;
import java.awt.GridBagLayout;

public class Bag extends JFrame {
    
    public static void main(String[] args) {
        Border ventana = new Border();
        ventana.setTitle("Ejemplo de Grid Bag Layout");
        ventana.setSize(300, 300);
        ventana.setDefaultCloseOperation(EXIT_ON_CLOSE);
        ventana.setLayout(new GridBagLayout());
        GridBagConstraints gbc = new GridBagConstraints();

        JButton btn1 = new JButton("1");
        JButton btn2 = new JButton("2");
        JButton btn3 = new JButton("3");
        JButton btn4 = new JButton("4");
        JButton btn5 = new JButton("5");

        gbc.gridy = 0;
        gbc.gridx = 0;
        ventana.add(btn1, gbc);

        gbc.gridy = 0;
        gbc.gridx = 1;
        ventana.add(btn2, gbc);
        
        gbc.gridy = 1;
        gbc.gridx = 0;
        ventana.add(btn3, gbc);
        
        gbc.gridy = 1;
        gbc.gridx = 1;
        ventana.add(btn4, gbc);
        
        gbc.gridy = 2;
        gbc.gridx = 0;
        gbc.gridwidth = 2;
        gbc.fill = GridBagConstraints.HORIZONTAL;
        ventana.add(btn5, gbc);
        
        ventana.setVisible(true);
    }
}
