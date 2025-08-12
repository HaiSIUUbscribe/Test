namespace A07LDH_3Mien
{
    partial class fr2WMP07
    {
        /// <summary>
        /// Required designer variable.
        /// </summary>
        private System.ComponentModel.IContainer components = null;

        /// <summary>
        /// Clean up any resources being used.
        /// </summary>
        /// <param name="disposing">true if managed resources should be disposed; otherwise, false.</param>
        protected override void Dispose(bool disposing)
        {
            if (disposing && (components != null))
            {
                components.Dispose();
            }
            base.Dispose(disposing);
        }

        #region Windows Form Designer generated code

        /// <summary>
        /// Required method for Designer support - do not modify
        /// the contents of this method with the code editor.
        /// </summary>
        private void InitializeComponent()
        {
            this.components = new System.ComponentModel.Container();
            System.ComponentModel.ComponentResourceManager resources = new System.ComponentModel.ComponentResourceManager(typeof(fr2WMP07));
            this.label1 = new System.Windows.Forms.Label();
            this.gBAudioInfo07 = new System.Windows.Forms.GroupBox();
            this.listBoxAuFile = new System.Windows.Forms.ListBox();
            this.aUDIOFILESBindingSource = new System.Windows.Forms.BindingSource(this.components);
            this.a07LDH_3MienDataSet = new A07LDH_3Mien.A07LDH_3MienDataSet();
            this.txtDesc = new System.Windows.Forms.TextBox();
            this.label12 = new System.Windows.Forms.Label();
            this.label11 = new System.Windows.Forms.Label();
            this.txtlen = new System.Windows.Forms.TextBox();
            this.txtext = new System.Windows.Forms.TextBox();
            this.txtsize = new System.Windows.Forms.TextBox();
            this.txtpath = new System.Windows.Forms.TextBox();
            this.txtfile = new System.Windows.Forms.TextBox();
            this.label10 = new System.Windows.Forms.Label();
            this.label9 = new System.Windows.Forms.Label();
            this.label8 = new System.Windows.Forms.Label();
            this.label7 = new System.Windows.Forms.Label();
            this.label6 = new System.Windows.Forms.Label();
            this.label5 = new System.Windows.Forms.Label();
            this.label4 = new System.Windows.Forms.Label();
            this.label3 = new System.Windows.Forms.Label();
            this.txtms = new System.Windows.Forms.TextBox();
            this.label2 = new System.Windows.Forms.Label();
            this.gBAudioTest07 = new System.Windows.Forms.GroupBox();
            this.axWMP1 = new AxWMPLib.AxWindowsMediaPlayer();
            this.button15 = new System.Windows.Forms.Button();
            this.button14 = new System.Windows.Forms.Button();
            this.button13 = new System.Windows.Forms.Button();
            this.button12 = new System.Windows.Forms.Button();
            this.button11 = new System.Windows.Forms.Button();
            this.button10 = new System.Windows.Forms.Button();
            this.button9 = new System.Windows.Forms.Button();
            this.button8 = new System.Windows.Forms.Button();
            this.button1 = new System.Windows.Forms.Button();
            this.btnInsert = new System.Windows.Forms.Button();
            this.btnUpdate = new System.Windows.Forms.Button();
            this.btnRecord = new System.Windows.Forms.Button();
            this.btnDelete = new System.Windows.Forms.Button();
            this.button6 = new System.Windows.Forms.Button();
            this.button7 = new System.Windows.Forms.Button();
            this.aUDIOFILESTableAdapter = new A07LDH_3Mien.A07LDH_3MienDataSetTableAdapters.AUDIOFILESTableAdapter();
            this.openFileDialog1 = new System.Windows.Forms.OpenFileDialog();
            this.gBAudioInfo07.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.aUDIOFILESBindingSource)).BeginInit();
            ((System.ComponentModel.ISupportInitialize)(this.a07LDH_3MienDataSet)).BeginInit();
            this.gBAudioTest07.SuspendLayout();
            ((System.ComponentModel.ISupportInitialize)(this.axWMP1)).BeginInit();
            this.SuspendLayout();
            // 
            // label1
            // 
            this.label1.AutoSize = true;
            this.label1.Font = new System.Drawing.Font("Verdana", 11.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.label1.ForeColor = System.Drawing.Color.FromArgb(((int)(((byte)(0)))), ((int)(((byte)(0)))), ((int)(((byte)(192)))));
            this.label1.Location = new System.Drawing.Point(12, 18);
            this.label1.Name = "label1";
            this.label1.Size = new System.Drawing.Size(687, 18);
            this.label1.TabIndex = 0;
            this.label1.Text = "[07 LDH] QUẢN LÝ FILEs ÂM THANH DÙNG THƯ VIỆN WMP.dll CỦA MS. WINDOWS";
            // 
            // gBAudioInfo07
            // 
            this.gBAudioInfo07.Controls.Add(this.listBoxAuFile);
            this.gBAudioInfo07.Controls.Add(this.txtDesc);
            this.gBAudioInfo07.Controls.Add(this.label12);
            this.gBAudioInfo07.Controls.Add(this.label11);
            this.gBAudioInfo07.Controls.Add(this.txtlen);
            this.gBAudioInfo07.Controls.Add(this.txtext);
            this.gBAudioInfo07.Controls.Add(this.txtsize);
            this.gBAudioInfo07.Controls.Add(this.txtpath);
            this.gBAudioInfo07.Controls.Add(this.txtfile);
            this.gBAudioInfo07.Controls.Add(this.label10);
            this.gBAudioInfo07.Controls.Add(this.label9);
            this.gBAudioInfo07.Controls.Add(this.label8);
            this.gBAudioInfo07.Controls.Add(this.label7);
            this.gBAudioInfo07.Controls.Add(this.label6);
            this.gBAudioInfo07.Controls.Add(this.label5);
            this.gBAudioInfo07.Controls.Add(this.label4);
            this.gBAudioInfo07.Controls.Add(this.label3);
            this.gBAudioInfo07.Controls.Add(this.txtms);
            this.gBAudioInfo07.Controls.Add(this.label2);
            this.gBAudioInfo07.Location = new System.Drawing.Point(15, 59);
            this.gBAudioInfo07.Name = "gBAudioInfo07";
            this.gBAudioInfo07.Size = new System.Drawing.Size(534, 371);
            this.gBAudioInfo07.TabIndex = 0;
            this.gBAudioInfo07.TabStop = false;
            this.gBAudioInfo07.Text = "[07 LDH] QUẢN LÝ THÔNG TIN FILES ÂM THANH";
            // 
            // listBoxAuFile
            // 
            this.listBoxAuFile.DataSource = this.aUDIOFILESBindingSource;
            this.listBoxAuFile.DisplayMember = "filename";
            this.listBoxAuFile.FormattingEnabled = true;
            this.listBoxAuFile.Location = new System.Drawing.Point(9, 61);
            this.listBoxAuFile.Name = "listBoxAuFile";
            this.listBoxAuFile.Size = new System.Drawing.Size(176, 290);
            this.listBoxAuFile.TabIndex = 1;
            this.listBoxAuFile.ValueMember = "filepath";
            // 
            // aUDIOFILESBindingSource
            // 
            this.aUDIOFILESBindingSource.DataMember = "AUDIOFILES";
            this.aUDIOFILESBindingSource.DataSource = this.a07LDH_3MienDataSet;
            // 
            // a07LDH_3MienDataSet
            // 
            this.a07LDH_3MienDataSet.DataSetName = "A07LDH_3MienDataSet";
            this.a07LDH_3MienDataSet.SchemaSerializationMode = System.Data.SchemaSerializationMode.IncludeSchema;
            // 
            // txtDesc
            // 
            this.txtDesc.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "description", true));
            this.txtDesc.Enabled = false;
            this.txtDesc.Location = new System.Drawing.Point(221, 273);
            this.txtDesc.Multiline = true;
            this.txtDesc.Name = "txtDesc";
            this.txtDesc.Size = new System.Drawing.Size(284, 52);
            this.txtDesc.TabIndex = 9;
            // 
            // label12
            // 
            this.label12.AutoSize = true;
            this.label12.Location = new System.Drawing.Point(232, 257);
            this.label12.Name = "label12";
            this.label12.Size = new System.Drawing.Size(37, 13);
            this.label12.TabIndex = 0;
            this.label12.Text = "Mô tả:";
            // 
            // label11
            // 
            this.label11.AutoSize = true;
            this.label11.Location = new System.Drawing.Point(468, 227);
            this.label11.Name = "label11";
            this.label11.Size = new System.Drawing.Size(37, 13);
            this.label11.TabIndex = 0;
            this.label11.Text = "s(giây)";
            // 
            // txtlen
            // 
            this.txtlen.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "length", true));
            this.txtlen.Enabled = false;
            this.txtlen.Location = new System.Drawing.Point(260, 224);
            this.txtlen.Name = "txtlen";
            this.txtlen.Size = new System.Drawing.Size(191, 20);
            this.txtlen.TabIndex = 8;
            // 
            // txtext
            // 
            this.txtext.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "ext", true));
            this.txtext.Enabled = false;
            this.txtext.Location = new System.Drawing.Point(306, 186);
            this.txtext.Name = "txtext";
            this.txtext.Size = new System.Drawing.Size(191, 20);
            this.txtext.TabIndex = 7;
            // 
            // txtsize
            // 
            this.txtsize.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "size", true));
            this.txtsize.Enabled = false;
            this.txtsize.Location = new System.Drawing.Point(296, 149);
            this.txtsize.Name = "txtsize";
            this.txtsize.Size = new System.Drawing.Size(171, 20);
            this.txtsize.TabIndex = 6;
            // 
            // txtpath
            // 
            this.txtpath.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "filepath", true));
            this.txtpath.Enabled = false;
            this.txtpath.Location = new System.Drawing.Point(296, 118);
            this.txtpath.Name = "txtpath";
            this.txtpath.Size = new System.Drawing.Size(209, 20);
            this.txtpath.TabIndex = 5;
            // 
            // txtfile
            // 
            this.txtfile.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "filename", true));
            this.txtfile.Enabled = false;
            this.txtfile.Location = new System.Drawing.Point(296, 88);
            this.txtfile.Name = "txtfile";
            this.txtfile.Size = new System.Drawing.Size(209, 20);
            this.txtfile.TabIndex = 4;
            // 
            // label10
            // 
            this.label10.AutoSize = true;
            this.label10.Location = new System.Drawing.Point(200, 227);
            this.label10.Name = "label10";
            this.label10.Size = new System.Drawing.Size(54, 13);
            this.label10.TabIndex = 0;
            this.label10.Text = "Chiều dài:";
            // 
            // label9
            // 
            this.label9.AutoSize = true;
            this.label9.Location = new System.Drawing.Point(191, 189);
            this.label9.Name = "label9";
            this.label9.Size = new System.Drawing.Size(109, 13);
            this.label9.TabIndex = 0;
            this.label9.Text = "Phần mở rộng (Ext...):";
            // 
            // label8
            // 
            this.label8.AutoSize = true;
            this.label8.Location = new System.Drawing.Point(392, 152);
            this.label8.Name = "label8";
            this.label8.Size = new System.Drawing.Size(32, 13);
            this.label8.TabIndex = 0;
            this.label8.Text = "KB(s)";
            // 
            // label7
            // 
            this.label7.AutoSize = true;
            this.label7.Location = new System.Drawing.Point(215, 152);
            this.label7.Name = "label7";
            this.label7.Size = new System.Drawing.Size(63, 13);
            this.label7.TabIndex = 0;
            this.label7.Text = "Kích thước:";
            // 
            // label6
            // 
            this.label6.AutoSize = true;
            this.label6.Location = new System.Drawing.Point(191, 121);
            this.label6.Name = "label6";
            this.label6.Size = new System.Drawing.Size(93, 13);
            this.label6.TabIndex = 0;
            this.label6.Text = "Đường dẫn (path):";
            // 
            // label5
            // 
            this.label5.AutoSize = true;
            this.label5.Location = new System.Drawing.Point(233, 91);
            this.label5.Name = "label5";
            this.label5.Size = new System.Drawing.Size(45, 13);
            this.label5.TabIndex = 0;
            this.label5.Text = "Tên file:";
            // 
            // label4
            // 
            this.label4.AutoSize = true;
            this.label4.Location = new System.Drawing.Point(239, 61);
            this.label4.Name = "label4";
            this.label4.Size = new System.Drawing.Size(39, 13);
            this.label4.TabIndex = 0;
            this.label4.Text = "Mã số:";
            // 
            // label3
            // 
            this.label3.AutoSize = true;
            this.label3.Font = new System.Drawing.Font("Verdana", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.label3.ForeColor = System.Drawing.Color.Red;
            this.label3.Location = new System.Drawing.Point(182, 31);
            this.label3.Name = "label3";
            this.label3.Size = new System.Drawing.Size(227, 13);
            this.label3.TabIndex = 0;
            this.label3.Text = "Thông tin chi tiết về file âm thanh";
            // 
            // txtms
            // 
            this.txtms.DataBindings.Add(new System.Windows.Forms.Binding("Text", this.aUDIOFILESBindingSource, "ms", true));
            this.txtms.Enabled = false;
            this.txtms.Location = new System.Drawing.Point(296, 58);
            this.txtms.Name = "txtms";
            this.txtms.Size = new System.Drawing.Size(209, 20);
            this.txtms.TabIndex = 3;
            // 
            // label2
            // 
            this.label2.AutoSize = true;
            this.label2.Font = new System.Drawing.Font("Verdana", 8.25F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.label2.ForeColor = System.Drawing.Color.Red;
            this.label2.Location = new System.Drawing.Point(6, 41);
            this.label2.Name = "label2";
            this.label2.Size = new System.Drawing.Size(129, 13);
            this.label2.TabIndex = 0;
            this.label2.Text = "Chọn file âm thanh";
            // 
            // gBAudioTest07
            // 
            this.gBAudioTest07.Controls.Add(this.axWMP1);
            this.gBAudioTest07.Controls.Add(this.button15);
            this.gBAudioTest07.Controls.Add(this.button14);
            this.gBAudioTest07.Controls.Add(this.button13);
            this.gBAudioTest07.Controls.Add(this.button12);
            this.gBAudioTest07.Controls.Add(this.button11);
            this.gBAudioTest07.Controls.Add(this.button10);
            this.gBAudioTest07.Controls.Add(this.button9);
            this.gBAudioTest07.Controls.Add(this.button8);
            this.gBAudioTest07.Controls.Add(this.button1);
            this.gBAudioTest07.Location = new System.Drawing.Point(555, 59);
            this.gBAudioTest07.Name = "gBAudioTest07";
            this.gBAudioTest07.Size = new System.Drawing.Size(563, 361);
            this.gBAudioTest07.TabIndex = 0;
            this.gBAudioTest07.TabStop = false;
            this.gBAudioTest07.Text = "[07 LDH] KIỂM (NGHE THỬ: TEST) FILES ÂM THANH";
            // 
            // axWMP1
            // 
            this.axWMP1.DataBindings.Add(new System.Windows.Forms.Binding("URL", this.aUDIOFILESBindingSource, "filepath", true));
            this.axWMP1.Enabled = true;
            this.axWMP1.Location = new System.Drawing.Point(72, 41);
            this.axWMP1.Name = "axWMP1";
            this.axWMP1.OcxState = ((System.Windows.Forms.AxHost.State)(resources.GetObject("axWMP1.OcxState")));
            this.axWMP1.Size = new System.Drawing.Size(420, 208);
            this.axWMP1.TabIndex = 2;
            // 
            // button15
            // 
            this.button15.Location = new System.Drawing.Point(433, 318);
            this.button15.Name = "button15";
            this.button15.Size = new System.Drawing.Size(124, 37);
            this.button15.TabIndex = 18;
            this.button15.Text = "Last Track";
            this.button15.UseVisualStyleBackColor = true;
            this.button15.Click += new System.EventHandler(this.button15_Click);
            // 
            // button14
            // 
            this.button14.Location = new System.Drawing.Point(292, 318);
            this.button14.Name = "button14";
            this.button14.Size = new System.Drawing.Size(135, 37);
            this.button14.TabIndex = 17;
            this.button14.Text = "Next Track";
            this.button14.UseVisualStyleBackColor = true;
            this.button14.Click += new System.EventHandler(this.button14_Click);
            // 
            // button13
            // 
            this.button13.Location = new System.Drawing.Point(143, 318);
            this.button13.Name = "button13";
            this.button13.Size = new System.Drawing.Size(142, 37);
            this.button13.TabIndex = 16;
            this.button13.Text = "Previous";
            this.button13.UseVisualStyleBackColor = true;
            this.button13.Click += new System.EventHandler(this.button13_Click);
            // 
            // button12
            // 
            this.button12.Location = new System.Drawing.Point(0, 318);
            this.button12.Name = "button12";
            this.button12.Size = new System.Drawing.Size(137, 37);
            this.button12.TabIndex = 15;
            this.button12.Text = "First Track";
            this.button12.UseVisualStyleBackColor = true;
            this.button12.Click += new System.EventHandler(this.button12_Click);
            // 
            // button11
            // 
            this.button11.Location = new System.Drawing.Point(455, 268);
            this.button11.Name = "button11";
            this.button11.Size = new System.Drawing.Size(102, 44);
            this.button11.TabIndex = 14;
            this.button11.Text = "Slower";
            this.button11.UseVisualStyleBackColor = true;
            this.button11.Click += new System.EventHandler(this.button11_Click);
            // 
            // button10
            // 
            this.button10.Location = new System.Drawing.Point(339, 268);
            this.button10.Name = "button10";
            this.button10.Size = new System.Drawing.Size(110, 44);
            this.button10.TabIndex = 13;
            this.button10.Text = "Faster";
            this.button10.UseVisualStyleBackColor = true;
            this.button10.Click += new System.EventHandler(this.button10_Click);
            // 
            // button9
            // 
            this.button9.Location = new System.Drawing.Point(235, 268);
            this.button9.Name = "button9";
            this.button9.Size = new System.Drawing.Size(100, 44);
            this.button9.TabIndex = 12;
            this.button9.Text = "Stop";
            this.button9.UseVisualStyleBackColor = true;
            this.button9.Click += new System.EventHandler(this.button9_Click);
            // 
            // button8
            // 
            this.button8.Location = new System.Drawing.Point(118, 268);
            this.button8.Name = "button8";
            this.button8.Size = new System.Drawing.Size(111, 44);
            this.button8.TabIndex = 11;
            this.button8.Text = "Pause";
            this.button8.UseVisualStyleBackColor = true;
            this.button8.Click += new System.EventHandler(this.button8_Click);
            // 
            // button1
            // 
            this.button1.BackColor = System.Drawing.SystemColors.Control;
            this.button1.Location = new System.Drawing.Point(9, 268);
            this.button1.Name = "button1";
            this.button1.Size = new System.Drawing.Size(103, 44);
            this.button1.TabIndex = 10;
            this.button1.Text = "Play";
            this.button1.UseVisualStyleBackColor = false;
            this.button1.Click += new System.EventHandler(this.button1_Click);
            // 
            // btnInsert
            // 
            this.btnInsert.Location = new System.Drawing.Point(12, 426);
            this.btnInsert.Name = "btnInsert";
            this.btnInsert.Size = new System.Drawing.Size(128, 57);
            this.btnInsert.TabIndex = 19;
            this.btnInsert.Text = "Nạp file mới";
            this.btnInsert.UseVisualStyleBackColor = true;
            this.btnInsert.Click += new System.EventHandler(this.btnInsert_Click);
            // 
            // btnUpdate
            // 
            this.btnUpdate.Location = new System.Drawing.Point(146, 426);
            this.btnUpdate.Name = "btnUpdate";
            this.btnUpdate.Size = new System.Drawing.Size(134, 57);
            this.btnUpdate.TabIndex = 20;
            this.btnUpdate.Text = "Sửa thông tin file";
            this.btnUpdate.UseVisualStyleBackColor = true;
            this.btnUpdate.Click += new System.EventHandler(this.btnUpdate_Click);
            // 
            // btnRecord
            // 
            this.btnRecord.Location = new System.Drawing.Point(299, 426);
            this.btnRecord.Name = "btnRecord";
            this.btnRecord.Size = new System.Drawing.Size(125, 57);
            this.btnRecord.TabIndex = 21;
            this.btnRecord.Text = "Ghi âm file mới";
            this.btnRecord.UseVisualStyleBackColor = true;
            // 
            // btnDelete
            // 
            this.btnDelete.Location = new System.Drawing.Point(441, 426);
            this.btnDelete.Name = "btnDelete";
            this.btnDelete.Size = new System.Drawing.Size(108, 57);
            this.btnDelete.TabIndex = 22;
            this.btnDelete.Text = "Xoá file";
            this.btnDelete.UseVisualStyleBackColor = true;
            this.btnDelete.Click += new System.EventHandler(this.btnDelete_Click);
            // 
            // button6
            // 
            this.button6.Location = new System.Drawing.Point(555, 426);
            this.button6.Name = "button6";
            this.button6.Size = new System.Drawing.Size(294, 57);
            this.button6.TabIndex = 23;
            this.button6.Text = "Đóng form, về màn hình chính";
            this.button6.UseVisualStyleBackColor = true;
            this.button6.Click += new System.EventHandler(this.button6_Click);
            // 
            // button7
            // 
            this.button7.Location = new System.Drawing.Point(864, 426);
            this.button7.Name = "button7";
            this.button7.Size = new System.Drawing.Size(248, 57);
            this.button7.TabIndex = 24;
            this.button7.Text = "Thoát App";
            this.button7.UseVisualStyleBackColor = true;
            this.button7.Click += new System.EventHandler(this.button7_Click);
            // 
            // aUDIOFILESTableAdapter
            // 
            this.aUDIOFILESTableAdapter.ClearBeforeFill = true;
            // 
            // openFileDialog1
            // 
            this.openFileDialog1.FileName = "openFileDialog1";
            // 
            // fr2WMP07
            // 
            this.AcceptButton = this.button1;
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Inherit;
            this.ClientSize = new System.Drawing.Size(1225, 508);
            this.Controls.Add(this.button7);
            this.Controls.Add(this.button6);
            this.Controls.Add(this.btnDelete);
            this.Controls.Add(this.btnRecord);
            this.Controls.Add(this.btnUpdate);
            this.Controls.Add(this.btnInsert);
            this.Controls.Add(this.gBAudioTest07);
            this.Controls.Add(this.gBAudioInfo07);
            this.Controls.Add(this.label1);
            this.Name = "fr2WMP07";
            this.Text = "[07 LDH] QUẢN LÝ FILEs ÂM THANH DÙNG THƯ VIỆN WMP.dll CỦA MS. WINDOWS";
            this.Load += new System.EventHandler(this.fr2WMPtt_Load);
            this.gBAudioInfo07.ResumeLayout(false);
            this.gBAudioInfo07.PerformLayout();
            ((System.ComponentModel.ISupportInitialize)(this.aUDIOFILESBindingSource)).EndInit();
            ((System.ComponentModel.ISupportInitialize)(this.a07LDH_3MienDataSet)).EndInit();
            this.gBAudioTest07.ResumeLayout(false);
            ((System.ComponentModel.ISupportInitialize)(this.axWMP1)).EndInit();
            this.ResumeLayout(false);
            this.PerformLayout();

        }

        #endregion

        private System.Windows.Forms.Label label1;
        private System.Windows.Forms.GroupBox gBAudioInfo07;
        private System.Windows.Forms.TextBox txtDesc;
        private System.Windows.Forms.Label label12;
        private System.Windows.Forms.Label label11;
        private System.Windows.Forms.TextBox txtlen;
        private System.Windows.Forms.TextBox txtext;
        private System.Windows.Forms.TextBox txtsize;
        private System.Windows.Forms.TextBox txtpath;
        private System.Windows.Forms.TextBox txtfile;
        private System.Windows.Forms.Label label10;
        private System.Windows.Forms.Label label9;
        private System.Windows.Forms.Label label8;
        private System.Windows.Forms.Label label7;
        private System.Windows.Forms.Label label6;
        private System.Windows.Forms.Label label5;
        private System.Windows.Forms.Label label4;
        private System.Windows.Forms.Label label3;
        private System.Windows.Forms.TextBox txtms;
        private System.Windows.Forms.Label label2;
        private System.Windows.Forms.GroupBox gBAudioTest07;
        private AxWMPLib.AxWindowsMediaPlayer axWMP1;
        private System.Windows.Forms.Button button15;
        private System.Windows.Forms.Button button14;
        private System.Windows.Forms.Button button13;
        private System.Windows.Forms.Button button12;
        private System.Windows.Forms.Button button11;
        private System.Windows.Forms.Button button10;
        private System.Windows.Forms.Button button9;
        private System.Windows.Forms.Button button8;
        private System.Windows.Forms.Button button1;
        private System.Windows.Forms.Button btnInsert;
        private System.Windows.Forms.Button btnUpdate;
        private System.Windows.Forms.Button btnRecord;
        private System.Windows.Forms.Button btnDelete;
        private System.Windows.Forms.Button button6;
        private System.Windows.Forms.Button button7;
        private System.Windows.Forms.ListBox listBoxAuFile;
        private A07LDH_3MienDataSet a07LDH_3MienDataSet;
        private System.Windows.Forms.BindingSource aUDIOFILESBindingSource;
        private A07LDH_3MienDataSetTableAdapters.AUDIOFILESTableAdapter aUDIOFILESTableAdapter;
        private System.Windows.Forms.OpenFileDialog openFileDialog1;
    }
}