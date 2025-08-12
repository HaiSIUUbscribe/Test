using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;
using System.IO;
using IrrKlang;

namespace A07LDH_3Mien
{
    public partial class frirrKLang07 : Form
    {
        public frirrKLang07()
        {
            InitializeComponent();
        }
        string audiopath = Path.GetDirectoryName(Path.GetDirectoryName(Application.StartupPath)) + "\\AudioFiles\\";
        //LẤY THƯ MỤC HIỆN TẠI (PATH) CỦA APP
        //Application.StartupPath = đường dẫn thư mục App \bin\Debug => để path của App lấy ra ngoài thư mục cha 2 lần
        //để lấy thư mục cha sử dụng System.IO.Path.GetDirectoryName(Application.StartupPath)

        //KHAI BÁO CÁC BIẾN TOÀN CỤC 
        ISoundEngine fn = new ISoundEngine();

        /// <summary>
        //PLAY SOUND 2D DÙNG irrKLang 
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private void btnStarStop_Click(object sender, EventArgs e)
        {
            fn.SoundVolume = 100; // Thang từ 0.0f đến 1.0f
            fn.Play2D(audiopath + "Beethoven's Symphony No. 9 (Scherzo).wma", true);
            MessageBox.Show("OK");
        } //private void btnStartStop_Click(object sender, EventArgs e)
    } //public partial class frirrKLang07 : Form
} //namespace A07LDH_3Mien
