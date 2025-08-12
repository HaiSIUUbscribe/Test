using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Windows.Forms;
using WMPLib;
using AxWMPLib;
using static System.Windows.Forms.VisualStyles.VisualStyleElement;
using static System.Windows.Forms.VisualStyles.VisualStyleElement.TrackBar;
using System.IO;// Lấy đường dẫn file âm thanh
namespace A07LDH_3Mien
{
    public partial class fr2WMP07 : Form
    {
        public fr2WMP07()
        {
            InitializeComponent(); //hàm thiết lập ko có thì giao diện mất
        }

        private void fr2WMPtt_Load(object sender, EventArgs e)
        {
            try
            {
                // TODO: This line of code loads data into the 'a07LDH_3MienDataSet.AudioFiles' table. You can move, or remove it, as needed.
                this.aUDIOFILESTableAdapter.Fill(this.a07LDH_3MienDataSet.AUDIOFILES);
            }
            catch (Exception ex)
            {
                MessageBox.Show("Có lỗi tải các files âm thanh lên danh sách ! " + ex.Message);
            }
        }//private void fr2WMP07_Load(object sender, EventArgs e)

        /// <summary>
        /// CLOSE FORM NÀY => MH CHÍNH
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private void button6_Click(object sender, EventArgs e)
        {
            DialogResult ch = MessageBox.Show("Thiệt là muốn đóng trang này không (Y/N)?", "Xác nhận", MessageBoxButtons.YesNo, MessageBoxIcon.Question);
            if (ch == DialogResult.Yes)
            {
                this.Close(); // Đóng Form này từ con trỏ This = CÂU LỆNH QUANG TRỌNG NHẤT
            }
        }//private void button6_Click(object sender, EventArgs e)

        /// <summary>
        /// THOÁT APP
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private void button7_Click(object sender, EventArgs e)
        {
            DialogResult ch = MessageBox.Show("Thiệt muốn THOÁT CHƯƠNG TRÌNH này không (Y/N)?", "Xác nhận", MessageBoxButtons.YesNo, MessageBoxIcon.Question);
            if (ch == DialogResult.Yes)
            {
                Application.Exit();
            }
        }//private void button7_Click(object sender, EventArgs e)

        /// <summary>
        /// LẬP TRÌNH THAO TÁC XỬ LÝ ÂM THANH 
        /// </summary>

        //Play = CHẠY FILE AUDIO FILES
        private void button1_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.play(); //chạy (play) file âm thanh hiện tại trên WMP
        }

        //Pause = TẠM DỪNG AUDIO FILES ĐANG CHẠY
        private void button8_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.pause();
        }

        //Stop = DỪNG AUDIO FILES ĐANG CHẠY
        private void button9_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.stop();
        }
        //Faster = CHẠY AUDIO FILES NHANH HƠN (do tìm)
        private void button10_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.fastForward();
        }
        //Faster than  = CHẠY AUDIO FILES NHANH HƠN NỮA (do tìm)
        private void button11_Click(object sender, EventArgs e)
        {
            axWMP1.Ctlcontrols.fastReverse();
        }
        //VỀ TRACK ĐẦU TIÊN
        private void button12_Click(object sender, EventArgs e)
        {
            listBoxAuFile.SelectedIndex = 0;
        }
        //CHẠY TRACK KẾ TRƯỚC; NẾU TRACK ĐẦU TIÊN => VỀ TRACK CUỐI
        private void button13_Click(object sender, EventArgs e)
        {
            if (listBoxAuFile.SelectedIndex > 0) listBoxAuFile.SelectedIndex--;
            else listBoxAuFile.SelectedIndex = listBoxAuFile.Items.Count - 1;
        }
        //CHẠY TRACK KẾ TIẾP; NẾU TRACK CUỐI => VỀ TRACK ĐẦU
        private void button14_Click(object sender, EventArgs e)
        {
            if (listBoxAuFile.SelectedIndex < listBoxAuFile.Items.Count - 1) listBoxAuFile.SelectedIndex++;
            else listBoxAuFile.SelectedIndex = 0;
        }
        //XUỐNG TRACK ĐẦU CUỐI CÙNG
        private void button15_Click(object sender, EventArgs e)
        {
            listBoxAuFile.SelectedIndex = listBoxAuFile.Items.Count - 1;
        }

        string audiopath = Path.GetDirectoryName(Path.GetDirectoryName(Application.StartupPath)) + "\\AudioFiles\\";
        /// <summary>
        /// NẠP THÊM FILE ÂM THANH
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        static DialogResult ch = DialogResult.No; //BIẾN TOÀN CỤC Giữ nút lệnh NSD đã chọn; khi Chọn file âm thanh dùng OpenFileDialog: Y = đồng ý chọn file, N = ko đồng ý(sẽ chọn lại, hoặc ko chọn)

        private void btnInsert_Click(object sender, EventArgs e)
        //B1:Cho || cấm các nút lệnh các khác và một số textbox liên quan thông tin file âm thanh mà NSD tự nhập (mã số, mô tả)
        {
            button9.PerformClick();
            txtms.Enabled = !txtms.Enabled;
            txtDesc.Enabled = !txtDesc.Enabled;

            btnUpdate.Enabled = !btnUpdate.Enabled;
            btnDelete.Enabled = !btnDelete.Enabled;
            btnRecord.Enabled = !btnRecord.Enabled;
            //B2: ĐỔI NHÃN (.TEXT) CỦA NÚT LỆNH : "Nạp..." <-> "Lưu..."

            if (btnInsert.Text == "Nạp file mới")
            {
                ch = openFileDialog1.ShowDialog();
                txtms.Text = "Nhập mã số!";
                txtDesc.Text = "";
                txtfile.Text = "";
                txtlen.Text = "";

                btnInsert.Text = "Lưu File mới";
            }
            else //B3: NẠP FILE ÂM THANH VÀO APP = GỒM 2 BƯỚC CƠ BẢN = COPY FILE ÂM THANH VÀO THƯ MỤC CỦA APP(AudioFiles) +Update THÔNG TIN FILE ÂM THANH VÀO DB
            {
                if (ch == DialogResult.OK)
                {
                    string tenfile = System.IO.Path.GetFileName(openFileDialog1.FileName);
                    //[1] COPY FILE ÂM THANH ĐÃ CHỌN VÀO THƯ MỤC ~\\AudioFiles
                    try
                    {
                        System.IO.File.Copy(openFileDialog1.FileName, audiopath + tenfile, true);
                        MessageBox.Show("Đã copy file âm thanh  vừa chọn vào app");
                    }
                    catch (System.Exception ex) { MessageBox.Show("Có lỗi copy file âm thanh:" + ex.Message); }
                    //[2] NẠP THÔNG TIN CỦA FILE ÂM THANH ĐÃ CHỌN VÀO DATABASE SQL
                    if (txtms.Text == "" || txtms.Text == "Nhập file [Phân biệt]")
                    {
                        MessageBox.Show("Không để trống mã file");
                    }
                    else
                    {
                        try
                        {
                            aUDIOFILESTableAdapter.Insert(txtms.Text.Trim(), tenfile, audiopath + tenfile, 0, "", 0, txtDesc.Text);
                            MessageBox.Show("Đã thêm file");
                        }
                        catch (System.Exception ex) { MessageBox.Show("Có lỗi file âm thanh:" + ex.Message); }
                    }
                    //B4: Tải file mới vừa nạp vào ListBox và nghe thử / axWMP = COPY xuống TỪ trên FrWMPManagement_Load(..)
                    try
                    {
                        // TODO: This line of code loads data into the 'a08VXT_GuitareDataSet1.AUDIOFILES' table. You can move, or remove it, as needed.
                        this.aUDIOFILESTableAdapter.Fill(this.a07LDH_3MienDataSet.AUDIOFILES);
                    }
                    catch (Exception ex) { MessageBox.Show("Có lỗi tải các files âm thanh lên danh sách ! " + ex.Message); }


                    btnInsert.Text = "Nạp file mới";
                }
                else
                {
                    MessageBox.Show("Bạn chưa chọn file âm thanh để nạp!");
                    btnInsert.Text = "Nạp file mới"; //Trả lại nhãn ban đầu
                }
            }
        }
        /// <summary>
        /// THAY ĐỔI THÔNG TIN FILE ÂM THANH: //SỬA THÔNG TIN FILE ÂM THANH ĐÃ CÓ TRONG APP 
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        /// 
        private void btnUpdate_Click(object sender, EventArgs e)

        {
            button9.PerformClick();
            txtDesc.Enabled = !txtDesc.Enabled;
            btnInsert.Enabled = !btnInsert.Enabled;
            btnRecord.Enabled = !btnRecord.Enabled;
            btnDelete.Enabled = !btnDelete.Enabled;

            //B2: ĐỔI NHÃN (.TEXT) CỦA NÚT LỆNH : "Sửa..." <-> "Lưu..."
            if (btnUpdate.Text == "Sửa thông tin file")
            //bắt đầu Sửa thông tin file âm thanh trong các TextBox ["Sửa thông tin files" copy từ Design sang, KHÔNG tự  nhập]
            {//Thông báo nhắc NSD cách sủa thông tin
                MessageBox.Show("Quý vị sửa mô tả file trong TextBox Mô tả phía trên, Không sửa được các thông tin khác."); //thông báo hướng dẫn NSD cách sửa thông tin file            
                btnUpdate.Text = "Lưu sau sửa"; //Đổi nhãn (.Text) thành2 "Lưu...": tự nhập
            }
            else//Sau khi NSD sửa thông tin xong =>Lưu thông tin file âm thanh sau sửa vào DB
            {//B3: SỬA THÔNG TIN FILE ÂM THANH  + Update THÔNG TIN SỬA VÀO DB
                try
                {
                    aUDIOFILESTableAdapter.Update(txtDesc.Text, txtms.Text.Trim());
                    MessageBox.Show("Đã lưu file thành công");
                    //Lưu THÔNG TIN FILE ÂM THANH sau Sửa VÀO DB [CÂU LỆNH QUANG TRỌNG]
                }
                catch (System.Exception ex)
                { MessageBox.Show("Có lỗi khi SỬA thông tin file âm thanh: " + ex.Message); }

                //B4: Tải file mới vừa nạp vào ListBox và nghe thử / axWMP = COPY xuống TỪ trên FrWMPManagement_Load(..)
                try
                {
                    this.aUDIOFILESTableAdapter.Fill(this.a07LDH_3MienDataSet.AUDIOFILES);
                    //nạp DB files âm thanh
                }
                catch (System.Exception ex)
                { MessageBox.Show("Có lỗi tải các files âm thanh lên danh sách ! " + ex.Message); }
                //B5: Đổi nhãn thành ban đầu
                btnUpdate.Text = "Sửa thông tin file";
                //Trả lại nhãn ban đầu ["Sửa thông tin files" copy từ Design sang, KHÔNG tự  nhập]                
            }//else Lưu thông tin file vào DB
        }

        /// <summary>
        /// Xóa file âm thanh
        /// </summary>
        /// <param name="sender"></param>
        /// <param name="e"></param>
        private void btnDelete_Click(object sender, EventArgs e)
        {
            button9.PerformClick();
            //B1: HỎI XÁC NHẬN
            DialogResult ch = MessageBox.Show("Thiệt xóa file âm thanh: " + txtms.Text.Trim() + " _ " + txtfile.Text.Trim() + " không(Y/N)?", "Xác nhận", MessageBoxButtons.YesNo, MessageBoxIcon.Question);

            //B2: XÓA Khi NSD Y
            if (ch == DialogResult.Yes)//NSD đồng ý Xóa
            { 
                try
                {
                    aUDIOFILESTableAdapter.Delete(txtms.Text.Trim());//XÓA FILE ÂM THANH [CÂU LỆNH QUANG TRỌNG]
                }
                catch (System.Exception ex)
                { MessageBox.Show("Có lỗi khi XÓA file âm thanh: " + ex.Message); }
                //B3: Tải các file sau xóa lên ListBox = COPY xuống TỪ trên FrWMPManagement_Load(..)
                try
                {
                    this.aUDIOFILESTableAdapter.Fill(this.a07LDH_3MienDataSet.AUDIOFILES);
                    //nạp DB files âm thanh
                }
                catch (System.Exception ex)
                { MessageBox.Show("Có lỗi tải các files âm thanh lên danh sách ! " + ex.Message); }
            }//If NSD Y
        } //private void btnDelete_Click(object sender, EventArgs e)
    }
}
