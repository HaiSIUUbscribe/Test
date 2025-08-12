using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using WMPLib;
using AxWMPLib;
using System.IO;
using System.Windows.Forms;

namespace A07LDH_3Mien
{
    public partial class AD22905LDHAI : Form
    {
        public AD22905LDHAI()
        {
            InitializeComponent();
        }

        private void AD22905LDHAI_Load(object sender, EventArgs e)
        {
            // TODO: This line of code loads data into the 'a07LDH_3MienDataSet1.AUDIOFILES' table. You can move, or remove it, as needed.
            try
            {
                this.aUDIOFILESTableAdapter.Fill(this.a07LDH_3MienDataSet1.AUDIOFILES);
            } catch (Exception ex)
            {
                MessageBox.Show("Lỗi tải file" + ex.Message);
            }

        }

        private void btnPlay_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.play();
        }

        private void btnPause_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.pause();
        }

        private void btnStop_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.stop();
        }

        private void btnFast_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.fastForward();
        }

        private void btnSlow_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.fastReverse();
        }

        private void firt_Click(object sender, EventArgs e)
        {
            listBoxAuFiles.SelectedIndex = 0;
        }

        private void previou_Click(object sender, EventArgs e)
        {
            listBoxAuFiles.SelectedIndex = listBoxAuFiles.Items.Count - 1;
        }

        private void next_Click(object sender, EventArgs e)
        {
            if (listBoxAuFiles.SelectedIndex < listBoxAuFiles.Items.Count - 1)
            {
                listBoxAuFiles.SelectedIndex = listBoxAuFiles.SelectedIndex + 1;
            }
        }

        private void last_Click(object sender, EventArgs e)
        {
            if (listBoxAuFiles.SelectedIndex > 0)
            {
                listBoxAuFiles.SelectedIndex = listBoxAuFiles.Items.Count - 1;
            }
        }

        private void btnUpdate_Click(object sender, EventArgs e)
        {
            btnStop.PerformClick();
            txtDesc.Enabled = !txtDesc.Enabled;
            btnInsert.Enabled = !btnInsert.Enabled;
            btnRecord.Enabled = !btnRecord.Enabled;
            btnDel.Enabled = !btnDel.Enabled;

            if (btnUpdate.Text == "sửa thông tin")
            {
                MessageBox.Show("Nhấn vào ô mô tả để sửa thông tin");
                btnUpdate.Text = "lưu thông tin";
            }
            else
            {
                try
                {
                    aUDIOFILESBindingSource.Update(txtDesc.Text, txtms.Text.Trim());
                }
                catch (Exception ex)
                {
                    MessageBox.Show("Lỗi sửa thông tin: " + ex.Message);
                }
                try
                {
                    this.aUDIOFILESBindingSource.Fill(this.a07LDH_3MienDataSet1.AUDIOFILES);
                }
                catch (Exception ex)
                {
                    MessageBox.Show("Lỗi tải lại dữ liệu: " + ex.Message);
                }
                btnUpdate.Text = "sửa thông tin";
            }
        }
}
    }
