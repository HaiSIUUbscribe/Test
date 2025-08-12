namespace A07LDH_3Mien
{
    partial class frirrKLang07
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
            this.btnStarStop = new System.Windows.Forms.Button();
            this.SuspendLayout();
            // 
            // btnStarStop
            // 
            this.btnStarStop.BackColor = System.Drawing.Color.WhiteSmoke;
            this.btnStarStop.Font = new System.Drawing.Font("Microsoft Sans Serif", 15.75F, System.Drawing.FontStyle.Bold, System.Drawing.GraphicsUnit.Point, ((byte)(0)));
            this.btnStarStop.ForeColor = System.Drawing.Color.Fuchsia;
            this.btnStarStop.Location = new System.Drawing.Point(167, 116);
            this.btnStarStop.Name = "btnStarStop";
            this.btnStarStop.Size = new System.Drawing.Size(561, 184);
            this.btnStarStop.TabIndex = 0;
            this.btnStarStop.Text = "Play Sound";
            this.btnStarStop.UseVisualStyleBackColor = false;
            this.btnStarStop.Click += new System.EventHandler(this.btnStarStop_Click);
            // 
            // frirrKLang07
            // 
            this.AutoScaleDimensions = new System.Drawing.SizeF(6F, 13F);
            this.AutoScaleMode = System.Windows.Forms.AutoScaleMode.Font;
            this.ClientSize = new System.Drawing.Size(852, 450);
            this.Controls.Add(this.btnStarStop);
            this.Name = "frirrKLang07";
            this.Text = "07 LDH: XỬ LÝ FILE ÂM THANH 2D DÙNG THƯ VIỆN irrKLang";
            this.ResumeLayout(false);

        }

        #endregion

        private System.Windows.Forms.Button btnStarStop;
    }
}