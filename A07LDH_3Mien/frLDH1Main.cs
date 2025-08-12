using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;

namespace A07LDH_3Mien
{
    public partial class frLDH1Main : Form
    {
        public frLDH1Main()
        {
            InitializeComponent();
        }

        //Nhảy đồng hồ trên thanh trạng thái
        private void timer1_Tick(object sender, EventArgs e)
        {
            toolStripStatusLabel2.Text = DateTime.Now.ToString("HH:mm:ss");
        }
        //Thoát chương trình
        private void thoátToolStripMenuItem1_Click(object sender, EventArgs e)
        {
            DialogResult ch = MessageBox.Show("Bạn muốn thoát (Y/N)?", "Xác nhận", MessageBoxButtons.YesNo, MessageBoxIcon.Question);
            if (DialogResult.Yes == ch)
            {
                //this.Close();//đóng form hiện tại (fr1main)
                Application.Exit(); //thoát toàn bộ chương trình
            }
        }// private void thoátToolStripMenuItem1_Click(object sender, EventArgs e)

        //Tắt các thành phần trên màn hình
        private void tắtMởThanhThựcĐơnMenuBarToolStripMenuItem1_Click(object sender, EventArgs e)
        {
            menuStrip1.Visible = !menuStrip1.Visible;
        }

        private void tắtMởThanhCôngCụToolBarToolStripMenuItem1_Click(object sender, EventArgs e)
        {
            toolStrip1.Visible = !toolStrip1.Visible;
        }

        private void tắtMởDòngTrạngTháiStatusBarToolStripMenuItem1_Click(object sender, EventArgs e)
        {
            statusStrip1.Visible = !statusStrip1.Visible;
        }

        private void tắtMởFormToolStripMenuItem_Click(object sender, EventArgs e)
        {
            this.Visible = !this.Visible; //con trỏ This là Form hiện tại
        }

        //GỌI FORM QUẢN LÝ ÂM THANH FrWMPManagement.cs dùng WMPLib
        private void quảnLýÂmThanhDùngWMPToolStripMenuItem1_Click(object sender, EventArgs e)
        {
            fr2WMP07 fr = new fr2WMP07(); //khai báo biến đối tượng quản lý Form QL Ân thanh
            fr.ShowDialog(); //hiện Form QL Âm thanh dưới dạng hộp thoại (Dialog) để quản lý âm thanh
        }//private void quảnLýÂmThanhDùngWMPToolStripMenuItem1_Click

        //GỌI FORM QUẢN LÝ ÂM THANH FrirrKLang.cs dùng thư viện irrKLang.dll
        private void quảnLýÂmThanhDùngIrrKlangToolStripMenuItem_Click(object sender, EventArgs e)
        {
            frirrKLang07 fr = new frirrKLang07(); //khai báo biến đối tượng quản lý Form QL Ân thanh
            fr.ShowDialog(); //hiện Form QL Âm thanh dưới dạng hộp thoại (Dialog) để quản lý âm thanh
        }
    }
}
