import java.awt.CardLayout;
import java.awt.Container;
import java.awt.event.ActionEvent;
import java.awt.event.ActionListener;

import javax.swing.JButton;
import javax.swing.JFrame;

public class Card extends JFrame implements ActionListener {
    private CardLayout card;
    private Container cont;

    public Card() {
        cont = this.getContentPane();
        card = new CardLayout();

        this.setName("Ejemplo de Card Layout");
        this.setSize(300, 300);
        this.setDefaultCloseOperation(EXIT_ON_CLOSE);
        this.setLayout(card);

        JButton btn1 = new JButton("1");
        JButton btn2 = new JButton("2");
        JButton btn3 = new JButton("3");
        JButton btn4 = new JButton("4");
        JButton btn5 = new JButton("5");

        btn1.addActionListener(this);
        btn2.addActionListener(this);
        btn3.addActionListener(this);
        btn4.addActionListener(this);
        btn5.addActionListener(this);

        cont.add(btn1);
        cont.add(btn2);
        cont.add(btn3);
        cont.add(btn4);
        cont.add(btn5);

        this.setVisible(true);
    }

    public static void main(String[] args) {
        Card ventana = new Card();
    }


    @Override
    public void actionPerformed(ActionEvent e) {
        card.next(cont);
    }
    
}
